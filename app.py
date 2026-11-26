from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    hasil_nama = None
    hasil_pesan = None

    # Mengecek apakah request yang masuk menggunakan method POST
    if request.method == 'POST':
        # Parsing parameter berdasarkan atribut 'name' pada input HTML
        hasil_nama = request.form.get('nama')
        hasil_pesan = request.form.get('pesan')

    # Mengirimkan kembali data hasil parsing ke index.html
    return render_template('index.html', nama=hasil_nama, pesan=hasil_pesan)

if __name__ == '__main__':
    app.run(debug=True)