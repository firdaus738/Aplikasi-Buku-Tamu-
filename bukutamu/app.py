from flask import Flask, render_template, request

app = Flask(__name__)

semua_pesan = []

@app.route('/', methods=['GET', 'POST'])
def buku_tamu():

    if request.method == 'GET':
        return render_template(
            'bukutamu.html',
            pesan_list=semua_pesan
        )

    else:
        nama = request.form.get('nama')
        pesan = request.form.get('pesan')

        semua_pesan.append({
            "nama": nama,
            "pesan": pesan
        })

        return render_template(
            'bukutamu.html',
            pesan_list=semua_pesan
        )

if __name__ == "__main__":
    app.run(debug=True)