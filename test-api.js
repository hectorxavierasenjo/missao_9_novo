const axios = require('axios');

const API_URL = 'http://localhost:3000/validar-senha';

// Função para testar a API
async function testarAPI() {
  console.log('🧪 Testando API de Validação de Senha\n');
  
  // Casos de teste
  const casosTeste = [
    {
      nome: 'Senha válida',
      senha: 'MinhaSenh@123',
      esperado: { valida: true }
    },
    {
      nome: 'Senha muito curta',
      senha: 'Abc1!',
      esperado: { valida: false, erros: ['A senha precisa ter no mínimo 8 caracteres'] }
    },
    {
      nome: 'Senha sem maiúscula',
      senha: 'minhasenha123!',
      esperado: { valida: false, erros: ['A senha precisa ter pelo menos 1 letra maiúscula'] }
    },
    {
      nome: 'Senha sem número',
      senha: 'MinhaSenha!',
      esperado: { valida: false, erros: ['A senha precisa ter pelo menos 1 número'] }
    },
    {
      nome: 'Senha sem caractere especial',
      senha: 'MinhaSenha123',
      esperado: { valida: false, erros: ['A senha precisa ter pelo menos 1 caractere especial (!@#$%^&*)'] }
    },
    {
      nome: 'Senha com múltiplos erros',
      senha: 'abc',
      esperado: { 
        valida: false, 
        erros: [
          'A senha precisa ter no mínimo 8 caracteres',
          'A senha precisa ter pelo menos 1 letra maiúscula',
          'A senha precisa ter pelo menos 1 número',
          'A senha precisa ter pelo menos 1 caractere especial (!@#$%^&*)'
        ]
      }
    }
  ];

  for (const caso of casosTeste) {
    try {
      console.log(`📝 Teste: ${caso.nome}`);
      console.log(`🔑 Senha: "${caso.senha}"`);
      
      const response = await axios.post(API_URL, { senha: caso.senha });
      
      console.log(`✅ Resposta:`, JSON.stringify(response.data, null, 2));
      console.log('─'.repeat(50));
      
    } catch (error) {
      console.log(`❌ Erro:`, error.response?.data || error.message);
      console.log('─'.repeat(50));
    }
  }
}

// Executar testes se o servidor estiver rodando
testarAPI().catch(console.error);
