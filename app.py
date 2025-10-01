from flask import Flask, render_template, request , redirect
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.sql import func
from flask_scss import Scss
from datetime import datetime, timezone
from response_api import ResponseAPI


app = Flask(__name__)
Scss(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///chats.db'
db = SQLAlchemy(app)


class Chats(db.Model):
    chat_id = db.Column(db.Integer, primary_key=True)
    message = db.Column(db.String(1000), nullable=False)
    responder = db.Column(db.Integer, nullable=False) # 0 for user , 1 for bot
    chat_time = db.Column(db.DateTime(timezone=True), default=func.now())

    def __repr__(self):
        return f'{self.chat_id}::{self.message}::{self.chat_time}'

@app.route('/', methods=['GET', 'POST'])
def chat():
    if request.method == 'POST':
        query_message = request.form['message']

        

        new_query = Chats(message = query_message, responder=0)

        try:
            db.session.add(new_query)
            db.session.commit()
        except Exception as e:
            return f'There was an issue adding your message {e}'
        
        bot_response = chatbot_response(query_message)
        new_response = Chats(message = bot_response, responder=1)

        try:
            db.session.add(new_response)
            db.session.commit()
        except Exception as e:
            return f'API call failed! {e}'
        
        return redirect('/')

    else:
        all_chats = Chats.query.order_by(Chats.chat_time).all()
        return render_template('index.html', chats=all_chats)


    # return render_template('index.html')

def chatbot_response(message):
    response_api = ResponseAPI(message)
    return response_api.get_response()

@app.route('/clear', methods=['POST'])
def clear_chat():
    try:
        db.session.query(Chats).delete()
        db.session.commit()
        return redirect('/')
    except Exception as e:
        return f'There was an issue clearing the chat {e}'


if __name__=="__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)