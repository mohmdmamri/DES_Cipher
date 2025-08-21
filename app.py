# app.py
from flask import Flask, render_template, request, redirect, url_for
from pyDes import des, CBC, ECB, PAD_PKCS5, PAD_NORMAL
import base64

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_super_secret_key_for_flash_messages'

# Map string names from the form to the actual library constants
MODES = {'CBC': CBC, 'ECB': ECB}
PAD_MODES = {'PAD_PKCS5': PAD_PKCS5, 'PAD_NORMAL': PAD_NORMAL}


@app.route('/')
def home():
    return redirect(url_for('home_page'))


@app.route('/home')
def home_page():
    # FIX: Pass notification=None to the template
    return render_template('home.html', notification=None)



@app.route('/how-to-use')
def how_to_use_page():
    # FIX: Pass notification=None to the template to avoid JSON error
    return render_template('how_to_use.html', notification=None)


@app.route('/encrypt', methods=['GET', 'POST'])
def encrypt_page():
    notification = None
    if request.method == 'POST':
        key_str = request.form.get('key')
        mode_str = request.form.get('mode')
        iv_str = request.form.get('iv')
        padding_str = request.form.get('padding')
        pad_char_str = request.form.get('pad_char')
        plaintext_str = request.form.get('plaintext')

        # --- Validation ---
        if len(key_str) != 8:
            notification = {'type': 'error', 'message': 'المفتاح يجب أن يكون 8 بايت بالضبط.'}
            return render_template('encrypt.html', notification=notification)
        if mode_str == 'CBC' and (not iv_str or len(iv_str) != 8):
            notification = {'type': 'error', 'message': 'في وضع CBC، يجب توفير IV بطول 8 بايت.'}
            return render_template('encrypt.html', notification=notification)
        if padding_str == 'PAD_NORMAL' and (not pad_char_str or len(pad_char_str) != 1):
            notification = {'type': 'error', 'message': 'في وضع PAD_NORMAL، يجب توفير حرف حشو واحد.'}
            return render_template('encrypt.html', notification=notification)

        try:
            # --- Data Preparation & Encryption ---
            key = key_str.encode()
            iv = iv_str.encode() if iv_str else None
            pad_char = pad_char_str.encode() if pad_char_str else None
            plaintext = plaintext_str.encode()

            des_obj = des(key, MODES[mode_str], iv, pad_char, PAD_MODES[padding_str])
            encrypted_data = des_obj.encrypt(plaintext)

            results = {
                'bytes': encrypted_data,
                'hex': encrypted_data.hex(),
                'base64': base64.b64encode(encrypted_data).decode('utf-8')
            }
            notification = {'type': 'success', 'message': 'تمت عملية التشفير بنجاح!'}
            return render_template('encrypt.html', results=results, notification=notification)

        except Exception as e:
            notification = {'type': 'error', 'message': f'حدث خطأ غير متوقع: {e}'}
            return render_template('encrypt.html', notification=notification)

    return render_template('encrypt.html', notification=notification)


@app.route('/decrypt', methods=['GET', 'POST'])
def decrypt_page():
    notification = None
    if request.method == 'POST':
        key_str = request.form.get('key')
        mode_str = request.form.get('mode')
        iv_str = request.form.get('iv')
        padding_str = request.form.get('padding')
        pad_char_str = request.form.get('pad_char')
        ciphertext_str = request.form.get('ciphertext')
        input_format = request.form.get('input_format')

        # --- Validation (Same as encryption) ---
        if len(key_str) != 8:
            notification = {'type': 'error', 'message': 'المفتاح يجب أن يكون 8 بايت بالضبط.'}
            return render_template('decrypt.html', notification=notification)
        # ... (add other validations as in encrypt)

        try:
            # --- Data Preparation & Decryption ---
            key = key_str.encode()
            iv = iv_str.encode() if iv_str else None
            pad_char = pad_char_str.encode() if pad_char_str else None

            if input_format == 'hex':
                ciphertext = bytes.fromhex(ciphertext_str)
            elif input_format == 'base64':
                ciphertext = base64.b64decode(ciphertext_str)

            des_obj = des(key, MODES[mode_str], iv, pad_char, PAD_MODES[padding_str])
            decrypted_data = des_obj.decrypt(ciphertext)

            notification = {'type': 'success', 'message': 'تم فك التشفير بنجاح!'}
            return render_template('decrypt.html', result=decrypted_data.decode('utf-8'), notification=notification)

        except Exception as e:
            notification = {'type': 'error', 'message': f'فشل فك التشفير. تأكد من صحة البيانات. الخطأ: {e}'}
            return render_template('decrypt.html', notification=notification)

    return render_template('decrypt.html', notification=notification)


if __name__ == '__main__':
    app.run(debug=True)