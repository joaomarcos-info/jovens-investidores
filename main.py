from flask import Flask, render_template, jsonify, request
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))  # DON'T CHANGE THIS !!!

app = Flask(__name__)

# Rotas principais
@app.route('/')
def index():
    return render_template('index.html')

# Rota para trilhas de aprendizado
@app.route('/api/trilhas', methods=['GET'])
def get_trilhas():
    # Simulação de dados de trilhas
    trilhas = [
        {
            'id': 1,
            'titulo': 'Fundamentos Financeiros',
            'nivel': 'Iniciante',
            'descricao': 'Aprenda conceitos básicos como orçamento, poupança, juros compostos e inflação.',
            'modulos': 3,
            'imagem': 'fundamentos.jpg'
        },
        {
            'id': 2,
            'titulo': 'Primeiros Investimentos',
            'nivel': 'Iniciante',
            'descricao': 'Conheça opções de baixo risco como Tesouro Direto, CDBs, LCIs e LCAs.',
            'modulos': 4,
            'imagem': 'investimentos.jpg'
        },
        {
            'id': 3,
            'titulo': 'Diversificação e Estratégia',
            'nivel': 'Intermediário',
            'descricao': 'Aprenda a montar uma carteira diversificada e desenvolver estratégias.',
            'modulos': 5,
            'imagem': 'diversificacao.jpg'
        },
        {
            'id': 4,
            'titulo': 'Investimentos Temáticos',
            'nivel': 'Avançado',
            'descricao': 'Explore áreas específicas como investimentos sustentáveis e tecnologia.',
            'modulos': 4,
            'imagem': 'tematicos.jpg'
        }
    ]
    return jsonify(trilhas)

# Rota para perfil do usuário
@app.route('/api/perfil/<int:user_id>', methods=['GET'])
def get_perfil(user_id):
    # Simulação de dados de perfil
    perfil = {
        'id': user_id,
        'nome': 'Usuário Exemplo',
        'nivel': 'Iniciante',
        'pontos': 120,
        'conquistas': ['Primeiro Login', 'Completou Introdução'],
        'trilhasEmAndamento': [1, 2]
    }
    return jsonify(perfil)

# Rota para carteira de investimentos
@app.route('/api/carteira/<int:user_id>', methods=['GET'])
def get_carteira(user_id):
    # Simulação de dados de carteira
    carteira = {
        'userId': user_id,
        'saldoTotal': 1000.00,
        'investimentos': [
            {'tipo': 'Tesouro Direto', 'valor': 500.00, 'rendimento': '5.5%'},
            {'tipo': 'CDB', 'valor': 300.00, 'rendimento': '4.8%'},
            {'tipo': 'Poupança', 'valor': 200.00, 'rendimento': '2.5%'}
        ]
    }
    return jsonify(carteira)

# Rota para sistema de gamificação
@app.route('/api/gamificacao/<int:user_id>', methods=['GET'])
def get_gamificacao(user_id):
    # Simulação de dados de gamificação
    gamificacao = {
        'userId': user_id,
        'nivel': 3,
        'pontos': {
            'experiencia': 450,
            'investimento': 320,
            'comunidade': 150
        },
        'conquistas': [
            {
                'id': 1,
                'nome': 'Primeiro Login',
                'descricao': 'Bem-vindo à plataforma!',
                'data': '2025-05-15',
                'icone': 'login.png'
            },
            {
                'id': 2,
                'nome': 'Completou Introdução',
                'descricao': 'Finalizou o módulo introdutório.',
                'data': '2025-05-16',
                'icone': 'intro.png'
            },
            {
                'id': 3,
                'nome': 'Primeiro Investimento',
                'descricao': 'Realizou seu primeiro investimento simulado.',
                'data': '2025-05-20',
                'icone': 'invest.png'
            }
        ],
        'desafiosAtivos': [
            {
                'id': 1,
                'nome': 'Economista da Semana',
                'descricao': 'Economize 10% da sua renda esta semana.',
                'progresso': 60,
                'recompensa': 50
            },
            {
                'id': 2,
                'nome': 'Mestre em Diversificação',
                'descricao': 'Tenha pelo menos 4 tipos diferentes de investimentos na sua carteira.',
                'progresso': 75,
                'recompensa': 100
            }
        ]
    }
    return jsonify(gamificacao)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
