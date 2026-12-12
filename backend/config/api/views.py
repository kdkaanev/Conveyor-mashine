from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db import connection

@api_view(['GET'])
def conveyor_status(request):
    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT counter, motor, mode, fault,
                   sensor_entry, sensor_exit, timestamp
            FROM conveyor_logs
            ORDER BY id DESC
            LIMIT 1
        """
        )
        row = cursor.fetchone()
    if row is None:
        return Response({"message": "No data available"})
    data = {
        "counter": row[0],
        "motor": row[1],
        "mode": row[2],
        "fault": row[3],
        "sensor_entry": row[4],
        "sensor_exit": row[5],
        "timestamp": row[6],
    }
    return Response(data)

@api_view(['GET'])
def conveyor_history(request):
    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT timestamp, counter, motor, mode, fault
            From (
                SELECT id,timestamp, counter, motor, mode, fault
                FROM conveyor_logs
                ORDER BY id DESC
                LIMIT 100
            ) AS recent
            ORDER BY id ASC
            """
        )
        rows = cursor.fetchall()
    data = [
        {
            "timestamp": row[0],
            "counter": row[1],
            "motor": row[2],
            "mode": row[3],
            "fault": row[4],
        } for row in rows
    ]
    
    return Response(data)


@api_view(['GET'])
def alarm_history(request):
    with connection.cursor() as cursor:
        cursor.execute("""
            WITH alarm_changes AS (
                SELECT
                    id,
                    timestamp,
                    fault,
                    LAG(fault) OVER (ORDER BY id) AS previous_fault
                FROM conveyor_logs
            )
            SELECT timestamp, fault
            FROM alarm_changes
            WHERE fault <> 'NO FAULT'
              AND (
                  previous_fault IS NULL
                  OR previous_fault <> fault
              )
            ORDER BY timestamp DESC
            LIMIT 50
        """)

        rows = cursor.fetchall()

    data = [
        {
            "timestamp": row[0],
            "fault": row[1],
        }
        for row in rows
    ]

    return Response(data)


@api_view(['GET'])
def production_rate(request):
    with connection.cursor() as cursor:
        cursor.execute("""
            WITH samples AS (
                SELECT
                    id,
                    timestamp,
                    counter,
                    LAG(counter) OVER (ORDER BY id) AS previous_counter
                FROM conveyor_logs
                ORDER BY id DESC
                LIMIT 1000
            ),
            production AS (
                SELECT
                    DATE_TRUNC('minute', timestamp) AS minute,
                    GREATEST(counter - previous_counter, 0) AS produced
                FROM samples
                WHERE previous_counter IS NOT NULL
            )
            SELECT
                minute,
                SUM(produced) AS parts
            FROM production
            GROUP BY minute
            ORDER BY minute ASC
        """)

        rows = cursor.fetchall()

    data = [
        {
            "minute": row[0],
            "parts": row[1],
        }
        for row in rows
    ]

    return Response(data)



@api_view(['GET'])
def production_statistics(request):
    with connection.cursor() as cursor:

        # Последен общ брой произведени детайли
        cursor.execute("""
            SELECT counter
            FROM conveyor_logs
            ORDER BY id DESC
            LIMIT 1
        """)
        row = cursor.fetchone()
        total_produced = row[0] if row else 0

        # Произведени детайли през последната минута
        
        cursor.execute("""
            WITH bounds AS (
                SELECT NOW() - INTERVAL '1 minute' AS start_time
            ),
            previous_sample AS (
                SELECT id, timestamp, counter
                FROM conveyor_logs
                WHERE timestamp < (SELECT start_time FROM bounds)
                ORDER BY timestamp DESC
                LIMIT 1
            ),
            recent_samples AS (
                SELECT id, timestamp, counter
                FROM conveyor_logs
                WHERE timestamp >= (SELECT start_time FROM bounds)
            ),
            samples AS (
                SELECT * FROM previous_sample
                UNION ALL
                SELECT * FROM recent_samples
            ),
            deltas AS (
                SELECT
                    id,
                    timestamp,
                    counter,
                    LAG(counter) OVER (ORDER BY timestamp, id) AS previous_counter
                FROM samples
            )
            SELECT COALESCE(
                SUM(
                    CASE
                        WHEN counter >= previous_counter
                            THEN counter - previous_counter
                        ELSE counter
                    END
                ), 0
            )
            FROM deltas
            WHERE timestamp >= (SELECT start_time FROM bounds)
              AND previous_counter IS NOT NULL
        """)
        parts_per_minute = cursor.fetchone()[0]


        # Време на работа и престой за последния час
        
        cursor.execute("""
            WITH bounds AS (
                SELECT
                    NOW() AS end_time,
                    NOW() - INTERVAL '1 hour' AS start_time
            ),
            previous_sample AS (
                SELECT id, timestamp, motor
                FROM conveyor_logs
                WHERE timestamp < (SELECT start_time FROM bounds)
                ORDER BY timestamp DESC
                LIMIT 1
            ),
            recent_samples AS (
                SELECT id, timestamp, motor
                FROM conveyor_logs
                WHERE timestamp >= (SELECT start_time FROM bounds)
            ),
            samples AS (
                SELECT * FROM previous_sample
                UNION ALL
                SELECT * FROM recent_samples
            ),
            sequenced AS (
                SELECT
                    id,
                    timestamp,
                    motor,
                    LEAD(timestamp) OVER (
                        ORDER BY timestamp, id
                    ) AS next_timestamp
                FROM samples
            ),
            intervals AS (
                SELECT
                    motor,
                    GREATEST(
                        timestamp,
                        bounds.start_time
                    ) AS interval_start,

                    LEAST(
                        CASE
                            WHEN next_timestamp IS NULL
                                 AND bounds.end_time - timestamp
                                     <= INTERVAL '10 seconds'
                                THEN bounds.end_time

                            WHEN next_timestamp IS NOT NULL
                                 AND next_timestamp - timestamp
                                     <= INTERVAL '10 seconds'
                                THEN next_timestamp

                            ELSE timestamp
                        END,
                        bounds.end_time
                    ) AS interval_end

                FROM sequenced
                CROSS JOIN bounds
            )
            SELECT
                COALESCE(SUM(
                    CASE WHEN motor
                        THEN EXTRACT(EPOCH FROM (
                            interval_end - interval_start
                        ))
                    ELSE 0 END
                ), 0),

                COALESCE(SUM(
                    CASE WHEN NOT motor
                        THEN EXTRACT(EPOCH FROM (
                            interval_end - interval_start
                        ))
                    ELSE 0 END
                ), 0)

            FROM intervals
            WHERE interval_end > interval_start
        """)

        runtime, downtime = cursor.fetchone()


    return Response({
        "total_produced": total_produced,
        "parts_per_minute": parts_per_minute,
        "motor_runtime_seconds": round(float(runtime)),
        "downtime_seconds": round(float(downtime)),
    })
