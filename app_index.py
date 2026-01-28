from venv import create
from flask import Flask, request, jsonify, render_template
import mysql.connector

app =Flask(__name__)

def create_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='Kanakam@1234',
        database='zomato'
    )

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/home')
def home_1():
    return render_template('home.html')

@app.route('/place_order', methods=['POST'])
def place_order():
    cursor = None
    connection = None
    try:
        order_data = request.get_json()
        print(order_data)
        customer_name = order_data.get('customer_name')  
        cart = order_data.get('items')
        address = order_data.get('address')

        if  not cart:
            return jsonify({"error": "Customer name, cart, or address missing."}), 400

        connection = create_connection()
        cursor = connection.cursor()

        user_id = 2 

        for item in cart:
            item_name = item['name']
            quantity = item['quantity']

            cursor.execute("SELECT item_id FROM items WHERE item_name = %s", (item_name,))
            result = cursor.fetchone()

            if not result:
                return jsonify({"error": f"Item {item_name} not found."}), 400

            item_id = result[0]


            sql = """
                INSERT INTO orders (user_id, customer_name, item_id, quantity, delivery_address)
                VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(sql, (user_id, customer_name, item_id, quantity, address))

        connection.commit()
        return jsonify({"message": "Order placed successfully!"}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()



if __name__ == '__main__':
    app.run(debug=True)

