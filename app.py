from flask import Flask, render_template, request
import psycopg2

app = Flask(__name__)

DB_NAME = "flights"


def get_db():
    return psycopg2.connect(dbname=DB_NAME)


@app.route("/", methods=["GET", "POST"])
def index():
    flights = None
    origin = ""
    destination = ""
    start_date = ""
    end_date = ""

    if request.method == "POST":
        origin = request.form["origin"].strip().upper()
        destination = request.form["destination"].strip().upper()
        start_date = request.form["start_date"]
        end_date = request.form["end_date"]

        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            """
            SELECT f.flight_number, f.departure_date, fs.origin_code,
                   fs.dest_code, fs.departure_time, fs.airline_name
            FROM Flight f
            JOIN FlightService fs ON f.flight_number = fs.flight_number
            WHERE fs.origin_code = %s
              AND fs.dest_code = %s
              AND f.departure_date BETWEEN %s AND %s
            ORDER BY f.departure_date, fs.departure_time
            """,
            (origin, destination, start_date, end_date),
        )
        flights = cur.fetchall()
        cur.close()
        conn.close()

    return render_template(
        "index.html",
        flights=flights,
        origin=origin,
        destination=destination,
        start_date=start_date,
        end_date=end_date,
    )


@app.route("/flight/<flight_number>/<departure_date>")
def flight_detail(flight_number, departure_date):
    conn = get_db()
    cur = conn.cursor()

    # Get flight info + capacity
    cur.execute(
        """
        SELECT fs.flight_number, fs.airline_name, fs.origin_code, fs.dest_code,
               fs.departure_time, f.departure_date, f.plane_type, a.capacity
        FROM Flight f
        JOIN FlightService fs ON f.flight_number = fs.flight_number
        JOIN Aircraft a ON f.plane_type = a.plane_type
        WHERE f.flight_number = %s AND f.departure_date = %s
        """,
        (flight_number, departure_date),
    )
    flight = cur.fetchone()

    # Count bookings
    cur.execute(
        """
        SELECT COUNT(*)
        FROM Booking
        WHERE flight_number = %s AND departure_date = %s
        """,
        (flight_number, departure_date),
    )
    booked = cur.fetchone()[0]

    cur.close()
    conn.close()

    available = flight[7] - booked  # capacity - booked

    return render_template(
        "flight_detail.html", flight=flight, booked=booked, available=available
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)
