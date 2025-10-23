const express = require('express');
const cors = require('cors');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());

// Função para validar senha usando regex
function validarSenha(senha) {
  const erros = [];
  
  // Regra 1: Mínimo de 8 caracteres
  if (senha.length < 8) {
    erros.push("A senha precisa ter no mínimo 8 caracteres");
  }
  
  // Regra 2: Pelo menos 1 letra maiúscula (usando regex)
  if (!/[A-Z]/.test(senha)) {
    erros.push("A senha precisa ter pelo menos 1 letra maiúscula");
  }
  
  // Regra 3: Pelo menos 1 número (usando regex)
  if (!/\d/.test(senha)) {
    erros.push("A senha precisa ter pelo menos 1 número");
  }
  
  // Regra 4: Pelo menos 1 caractere especial (usando regex)
  if (!/[!@#$%^&*()_+\-=\[\]{};':"\\|,.<>\/?]/.test(senha)) {
    erros.push("A senha precisa ter pelo menos 1 caractere especial (!@#$%^&*)");
  }
  
  return {
    valida: erros.length === 0,
    erros: erros
  };
}

// Endpoint POST /validar-senha
app.post('/validar-senha', (req, res) => {
  try {
    const { senha } = req.body;
    
    // Verificar se a senha foi fornecida
    if (!senha) {
      return res.status(400).json({
        valida: false,
        erros: ["A senha é obrigatória"]
      });
    }
    
    // Validar a senha
    const resultado = validarSenha(senha);
    
    // Retornar resposta baseada na validação
    if (resultado.valida) {
      res.json({ valida: true });
    } else {
      res.json({
        valida: false,
        erros: resultado.erros
      });
    }
    
  } catch (error) {
    res.status(500).json({
      valida: false,
      erros: ["Erro interno do servidor"]
    });
  }
});

// Endpoint de teste para verificar se a API está funcionando
app.get('/health', (req, res) => {
  res.json({ 
    status: 'OK', 
    message: 'API de validação de senha está funcionando',
    timestamp: new Date().toISOString()
  });
});

// Iniciar servidor
app.listen(PORT, () => {
  console.log(`🚀 Servidor rodando na porta ${PORT}`);
  console.log(`📡 Endpoint disponível: http://localhost:${PORT}/validar-senha`);
  console.log(`🏥 Health check: http://localhost:${PORT}/health`);
});

module.exports = app;
