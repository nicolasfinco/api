from flask import Flask, jsonify, request
from main import app, con

@app.route('/livro', methods=['GET'])
def livro():
    try:
        cur =con.cursor()
        cur.execute('SELECT id_livros, titulo, autor, ano_publicacao from livro')
        livros = cur.fetchall()
        livros_lista = []
        for livro in livros:
            livros_lista.append({
                'id_livros':livro[0]
                , 'titulo':livro[1]
                , 'autor':livro[2]
                , 'ano_publicacao':livro[3]
            })

        return jsonify(mensagem='lista de livros', livros=livros_lista)
    except Exception as e:
        return jsonify({"message": "deu ruim"}), 500
    finally:
        cur.close()

@app.route('/adicionar_livro', methods=['POST'])
def adicionar_livro():
    dados = request.get_json()
    titulo = dados.get('titulo')
    autor = dados.get('autor')
    ano_publicacao = dados.get('ano_publicacao')

    try:
        cursor = con.cursor()

        cursor.execute(
            "SELECT 1 FROM LIVROS WHERE TITULO = ?",
            (titulo,)
        )

        if cursor.fetchone():
            return jsonify(mensagem="JÁ TEM LIVRO COM ESSE NOME"), 400

        cursor.execute("""
            INSERT INTO LIVROS (TITULO, AUTOR, ANO_PUBLICACAO)
            VALUES (?, ?, ?)
        """, (titulo, autor, ano_publicacao))

        con.commit()

        return jsonify({
            'message': 'Livro cadastrado com sucesso',
            'livro': {
                'titulo': titulo,
                'autor': autor,
                'ano_publicacao': ano_publicacao
            }
        }), 201

    except Exception as e:
        return jsonify(mensagem="Deu ruim no adicionar livros"), 500

    finally:
        cursor.close()









@app.route('/editar_livros/<int:id>', methods=['PUT'])
def editar_Livros(id):
    cur = con.cursor()
    cur.execute("""select id_livros, titulo, autor, ano_publicacao
                    from livro
                    where id_livros = ? """, (id,))
    tem_livro = cur.fetchone()
    if not tem_livro:
        cur.close()
        return jsonify({"error": "livro não encontrado"}), 404

    data = request.get_json()
    titulo = data.get('titulo')
    autor = data.get('autor')
    ano_publicacao = data.get('ano_publicacao')


    cur.execute(""" update livro set titulo = ?, autor = ?, ano_publicacao = ?
                where id_livros = ? """, (titulo, autor, ano_publicacao, id))
    con.commit()
    cur.close()

    return jsonify({'message': 'Livro autalizado com sucesso',
                    'livro':
                        {
                            'id_livro': id,
                            'titulo': titulo,
                            'autor': autor,
                            'ano_publicacao': ano_publicacao
                        }
                    })

@app.route('/deletar_livros/<int:id>', methods=['DELETE'])
def deletar_livros(id):
    cur = con.cursor()
    cur.execute("select 1 from livro where id_livros = ?", (id,))
    if not cur.fetchone():
        cur.close()
        return jsonify({"error": "livro nao encontrado"}), 404

    cur.execute("delete from livro where id_livros = ?", (id,))
    con.commit()
    cur.close()

    return jsonify(
        {
            "message": "Livro excluido com sucesso",
            'id_livro': id
        }
    )


@app.route('/usuario', methods=['GET'])
def usuario():
    try:
        cur = con.cursor()
        cur.execute('SELECT id_usuario, nome, usuario, senha FROM usuario')
        usuarios = cur.fetchall()

        usuarios_lista = []
        for u in usuarios:
            usuarios_lista.append({
                'id_usuario': u[0],
                'nome': u[1],
                'usuario': u[2],
                'senha': u[3]
            })

        return jsonify(mensagem='lista de usuarios', usuarios=usuarios_lista)

    except Exception as e:
        return jsonify({"message": "deu ruim"}), 500

    finally:
        cur.close()


@app.route('/adicionar_usuario', methods=['POST'])
def adicionar_usuario():
    dados = request.get_json()
    nome = dados.get('nome')
    usuario = dados.get('usuario')
    senha = dados.get('senha')

    try:
        cursor = con.cursor()

        # ===== valida senha forte =====
        maiuscula = minuscula = numero = caracterpcd = False

        for s in senha:
            if s.isupper():
                maiuscula = True
            if s.islower():
                minuscula = True
            if s.isdigit():
                numero = True
            if not s.isalnum():
                caracterpcd = True

        if len(senha) < 8 or len(senha) > 12:
            return jsonify(mensagem="A senha deve ter entre 8 e 12 caracteres."), 400

        if not (maiuscula and minuscula and numero and caracterpcd):
            return jsonify(
                mensagem="Senha fraca: precisa maiúscula, minúscula, número e caractere especial."
            ), 400
        # ==============================

        # verifica login duplicado
        cursor.execute(
            "SELECT 1 FROM USUARIO WHERE USUARIO = ?",
            (usuario,)
        )

        if cursor.fetchone():
            return jsonify(mensagem="JÁ TEM USUARIO COM ESSE LOGIN"), 400

        cursor.execute("""
            INSERT INTO USUARIO (NOME, USUARIO, SENHA)
            VALUES (?, ?, ?)
        """, (nome, usuario, senha))

        con.commit()

        return jsonify({
            'message': 'Usuario cadastrado com sucesso',
            'usuario': {
                'nome': nome,
                'usuario': usuario
            }
        }), 201

    except Exception as e:
        return jsonify(mensagem="Deu ruim no adicionar usuario"), 500

    finally:
        cursor.close()


