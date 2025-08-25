// Arquivo principal para o site de investimentos para jovens
// Este é um protótipo inicial da estrutura do site

const express = require('express');
const app = express();
const port = 3000;

// Configuração básica
app.use(express.static('public'));
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Rotas principais
app.get('/', (req, res) => {
  res.sendFile(__dirname + '/public/index.html');
});

// Rota para trilhas de aprendizado
app.get('/trilhas', (req, res) => {
  // Aqui seriam carregadas as trilhas de aprendizado do banco de dados
  const trilhas = [
    { id: 1, titulo: 'Fundamentos Financeiros', nivel: 'Iniciante' },
    { id: 2, titulo: 'Primeiros Investimentos', nivel: 'Iniciante' },
    { id: 3, titulo: 'Diversificação e Estratégia', nivel: 'Intermediário' },
    { id: 4, titulo: 'Investimentos Temáticos', nivel: 'Avançado' }
  ];
  res.json(trilhas);
});

// Rota para perfil do usuário
app.get('/perfil/:id', (req, res) => {
  // Aqui seriam carregados os dados do perfil do banco de dados
  const perfil = {
    id: req.params.id,
    nome: 'Usuário Exemplo',
    nivel: 'Iniciante',
    pontos: 120,
    conquistas: ['Primeiro Login', 'Completou Introdução'],
    trilhasEmAndamento: [1, 2]
  };
  res.json(perfil);
});

// Rota para carteira de investimentos
app.get('/carteira/:userId', (req, res) => {
  // Aqui seriam carregados os dados da carteira do banco de dados
  const carteira = {
    userId: req.params.userId,
    saldoTotal: 1000.00,
    investimentos: [
      { tipo: 'Tesouro Direto', valor: 500.00, rendimento: '5.5%' },
      { tipo: 'CDB', valor: 300.00, rendimento: '4.8%' },
      { tipo: 'Poupança', valor: 200.00, rendimento: '2.5%' }
    ]
  };
  res.json(carteira);
});

// Iniciar o servidor
app.listen(port, () => {
  console.log(`Servidor rodando em http://localhost:${port}`);
});
