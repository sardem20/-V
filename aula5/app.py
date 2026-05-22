import flask from Flask, render_template
import dados from usuario
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('base.html')
        'base.html',
        usuarios=usuarios

@app.route('/rasta')
def usuario(id):
    usuario = usuarios[id]
    
    return render_template(
        'base.html',
        usuario=usuario
    )
    if __name__ == '__main__':
        app.run(debug=True)
