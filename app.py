from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/guess_number', methods=['GET', 'POST'])
def guess_number():
    if 'number' not in session:
        session['number'] = random.randint(1, 100)
        session['attempts'] = 0
    if request.method == 'POST':
        guess = int(request.form['guess'])
        session['attempts'] += 1
        if guess < session['number']:
            message = 'Too low!'
        elif guess > session['number']:
            message = 'Too high!'
        else:
            message = f'Correct! You guessed in {session["attempts"]} attempts.'
            session.pop('number')
            session.pop('attempts')
            return render_template('guess_number.html', message=message, game_over=True)
        return render_template('guess_number.html', message=message)
    return render_template('guess_number.html')

@app.route('/rock_paper_scissors', methods=['GET', 'POST'])
def rock_paper_scissors():
    choices = ['rock', 'paper', 'scissors']
    if request.method == 'POST':
        user_choice = request.form['choice']
        computer_choice = random.choice(choices)
        if user_choice == computer_choice:
            result = 'Draw!'
        elif (user_choice == 'rock' and computer_choice == 'scissors') or \
             (user_choice == 'paper' and computer_choice == 'rock') or \
             (user_choice == 'scissors' and computer_choice == 'paper'):
            result = 'You win!'
        else:
            result = 'You lose!'
        return render_template('rock_paper_scissors.html', user_choice=user_choice, computer_choice=computer_choice, result=result)
    return render_template('rock_paper_scissors.html')

@app.route('/hangman', methods=['GET', 'POST'])
def hangman():
    words = ['python', 'flask', 'game', 'computer', 'mouse']
    if 'word' not in session:
        session['word'] = random.choice(words)
        session['guessed'] = []
        session['wrong'] = 0
    word = session['word']
    guessed = session['guessed']
    display = ''.join([letter if letter in guessed else '_' for letter in word])
    if request.method == 'POST':
        letter = request.form['letter'].lower()
        if letter not in guessed:
            guessed.append(letter)
            if letter not in word:
                session['wrong'] += 1
        display = ''.join([letter if letter in guessed else '_' for letter in word])
        if '_' not in display:
            message = 'You win!'
            session.pop('word')
            session.pop('guessed')
            session.pop('wrong')
            return render_template('hangman.html', display=display, message=message, game_over=True)
        elif session['wrong'] >= 6:
            message = f'You lose! The word was {word}'
            session.pop('word')
            session.pop('guessed')
            session.pop('wrong')
            return render_template('hangman.html', display=display, message=message, game_over=True)
        return render_template('hangman.html', display=display)
    return render_template('hangman.html', display=display)

@app.route('/fibonacci', methods=['GET', 'POST'])
def fibonacci():
    if request.method == 'POST':
        guess = int(request.form['guess'])
        seq = [1, 1, 2, 3, 5, 8, 13, 21]
        if guess == 34:
            message = 'Correct! Next is 34.'
        else:
            message = 'Wrong! Next is 34.'
        return render_template('fibonacci.html', seq=seq, message=message)
    seq = [1, 1, 2, 3, 5, 8, 13, 21]
    return render_template('fibonacci.html', seq=seq)

@app.route('/tetris')
def tetris():
    return render_template('tetris.html')

if __name__ == '__main__':
    app.run(debug=True)