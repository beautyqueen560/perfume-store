from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html>
    <head>
        <title>Perfume Store</title>
        <style>
            body {
                font-family: Arial;
                text-align: center;
                background: #f4f4f4;
            }
            .product {
                display: inline-block;
                background: white;
                padding: 20px;
                margin: 20px;
                border-radius: 10px;
                box-shadow: 0 0 10px gray;
            }
            img {
                width: 150px;
                height: 150px;
                object-fit: cover;
            }
            button {
                background: black;
                color: white;
                padding: 10px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
            }
        </style>
    </head>
    <body>

        <h1>🌸 My Perfume Store 🌸</h1>

        <div class="product">
            <img src="https://cdn.pixabay.com/photo/2017/08/06/10/37/perfume-2591495_1280.jpg">
            <h2>Chanel No.5</h2>
            <p>Price: $120</p>
            <button>Buy Now</button>
        </div>

        <div class="product">
            <img src="https://cdn.pixabay.com/photo/2016/11/29/05/08/perfume-1869821_1280.jpg">
            <h2>Dior Sauvage</h2>
            <p>Price: $150</p>
            <button>Buy Now</button>
        </div>

        <div class="product">
            <img src="https://cdn.pixabay.com/photo/2016/03/27/21/16/perfume-1284416_1280.jpg">
            <h2>Gucci Bloom</h2>
            <p>Price: $110</p>
            <button>Buy Now</button>
        </div>

        <div class="product">
            <img src="https://cdn.pixabay.com/photo/2017/03/27/13/49/perfume-2178982_1280.jpg">
            <h2>Versace Eros</h2>
            <p>Price: $130</p>
            <button>Buy Now</button>
        </div>

    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)