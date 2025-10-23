# 🔐 API de Validação de Senha

Um microsserviço completo para validação de senhas com regras específicas de segurança, implementado em Node.js/Express e Python, com frontend moderno.

## 🎯 Objetivo

Implementar um endpoint que recebe dados de senha, processa-os com base em regras de validação e retorna uma resposta estruturada, sem necessidade de banco de dados.

## 🚀 Tecnologias Utilizadas

- **Node.js** - Runtime JavaScript
- **Express.js** - Framework web
- **Python** - Servidor alternativo
- **HTML/CSS/JavaScript** - Frontend moderno
- **Regex** - Expressões regulares para validação (Desafio Bônus ✅)

## 📋 Regras de Validação

A API valida senhas com base nas seguintes regras:

1. **Mínimo de 8 caracteres**
2. **Pelo menos 1 letra maiúscula** (A-Z)
3. **Pelo menos 1 número** (0-9)
4. **Pelo menos 1 caractere especial** (!@#$%^&*()_+-=[]{}|;':",./<>?)

## 🛠️ Instalação e Execução

### Opção 1: Node.js (Recomendado)

```bash
# Instalar dependências
npm install

# Executar servidor
npm start
```

### Opção 2: Python

```bash
# Executar servidor Python
python3 servidor_simples.py
```

### Opção 3: Frontend Standalone

Abra `index-funcional.html` diretamente no navegador - funciona sem servidor!

## 📡 Endpoints

### POST /validar-senha

Valida uma senha de acordo com as regras estabelecidas.

**Request Body:**
```json
{
  "senha": "MinhaSenh@123"
}
```

**Resposta - Senha Válida:**
```json
{
  "valida": true
}
```

**Resposta - Senha Inválida:**
```json
{
  "valida": false,
  "erros": [
    "A senha precisa ter no mínimo 8 caracteres",
    "A senha precisa ter pelo menos 1 letra maiúscula"
  ]
}
```

### GET /health

Endpoint de verificação de saúde da API.

**Resposta:**
```json
{
  "status": "OK",
  "message": "API de validação de senha está funcionando",
  "timestamp": "2024-01-15T10:30:00.000Z"
}
```

## 🧪 Testando a API

### 1. Interface Web (Recomendado)
- Abra `index-funcional.html` no navegador
- Use os botões de exemplo para testar diferentes senhas
- Digite senhas personalizadas no campo de texto

### 2. Via Terminal (curl)
```bash
# Senha válida
curl -X POST http://localhost:3000/validar-senha \
  -H "Content-Type: application/json" \
  -d '{"senha": "MinhaSenh@123"}'

# Senha inválida
curl -X POST http://localhost:3000/validar-senha \
  -H "Content-Type: application/json" \
  -d '{"senha": "abc"}'
```

## 🏆 Desafio Bônus Concluído

✅ **Implementação com Expressões Regulares (Regex)**

Todas as validações de caracteres (maiúscula, número, especial) foram implementadas utilizando regex ao invés de múltiplos ifs ou loops:

- `/[A-Z]/` - Valida letras maiúsculas
- `/\d/` - Valida números
- `/[!@#$%^&*()_+\-=\[\]{};':"\\|,.<>\/?]/` - Valida caracteres especiais

## 📝 Relato: Por que validar dados no backend?

**"Por que validar dados no backend, mesmo que o frontend já faça essa validação?"**

A validação no backend é fundamental por várias razões críticas de segurança e confiabilidade:

### 🔒 **Segurança**
- **Única fonte da verdade**: O frontend pode ser manipulado pelo usuário. Validações apenas no frontend são facilmente contornadas.
- **Proteção contra ataques**: Previne tentativas de bypass das validações através de ferramentas de desenvolvedor ou requisições diretas à API.

### 🛡️ **Confiabilidade**
- **Integridade dos dados**: Garante que apenas dados válidos sejam processados pelo sistema.
- **Consistência**: Mantém as regras de negócio centralizadas e aplicadas uniformemente.

### 🎯 **Experiência do usuário**
- **Feedback preciso**: Fornece mensagens de erro consistentes e detalhadas.
- **Validação em tempo real**: Permite validação assíncrona sem recarregar a página.

### 🏗️ **Arquitetura**
- **Separação de responsabilidades**: Frontend foca na UX, backend na lógica de negócio.
- **Reutilização**: A mesma API pode ser consumida por diferentes frontends (web, mobile, etc.).

**Conclusão**: A validação no backend não é redundante, mas sim uma camada essencial de segurança que complementa a validação do frontend, garantindo a integridade e segurança dos dados em qualquer cenário.

## 📊 Badge Desbloqueado

🏆 **Guardião Lógico** - XP: 115 pontos
- ✅ 100 pontos base
- ✅ +15 pontos bônus (implementação com regex)

## 📁 Estrutura do Projeto

```
validacao-senha-api/
├── index.html                    # Frontend com backend
├── index-funcional.html          # Frontend standalone (recomendado)
├── server.js                     # Servidor Node.js
├── servidor_simples.py           # Servidor Python
├── package.json                  # Dependências Node.js
├── requirements.txt              # Dependências Python
├── test-api.js                   # Script de testes Node.js
├── testar_python.py              # Script de testes Python
├── README.md                     # Documentação completa
├── exemplos-uso.md               # Exemplos de uso
├── DEMONSTRACAO.md               # Demonstração visual
└── .gitignore                    # Arquivos ignorados pelo Git
```

## 🎨 Frontend

### Características
- **Design responsivo** com gradientes modernos
- **Interface intuitiva** com ícones Font Awesome
- **Validação em tempo real** enquanto digita
- **Botões de exemplo** para testes rápidos
- **Feedback visual** com cores semânticas
- **Animações CSS** suaves

### Funcionalidades
- Toggle de visibilidade da senha
- Loading states durante validação
- Exibição da resposta JSON
- Indicador de status da API
- Validação instantânea

## 🧪 Exemplos de Teste

### Senhas Válidas
- `MinhaSenh@123`
- `SenhaForte2024!`
- `MyPassword#1`

### Senhas Inválidas
- `abc` (múltiplos erros)
- `minhasenha123!` (sem maiúscula)
- `MinhaSenha!` (sem número)
- `MinhaSenha123` (sem especial)
- `Abc1!` (muito curta)

## 🚀 Como Executar

### Método 1: Frontend Standalone (Mais Fácil)
1. Abra `index-funcional.html` no navegador
2. Teste imediatamente - sem instalações!

### Método 2: Com Servidor
1. Instale Node.js ou Python
2. Execute o servidor correspondente
3. Abra `index.html` no navegador

## 📸 Screenshots

### Senha Válida
```
POST /validar-senha
{"senha": "MinhaSenh@123"}

Response: {"valida": true}
```

### Senha Inválida
```
POST /validar-senha
{"senha": "abc"}

Response: {
  "valida": false,
  "erros": [
    "A senha precisa ter no mínimo 8 caracteres",
    "A senha precisa ter pelo menos 1 letra maiúscula",
    "A senha precisa ter pelo menos 1 número",
    "A senha precisa ter pelo menos 1 caractere especial (!@#$%^&*)"
  ]
}
```

## 👨‍💻 Autor

**Hector Asenjo** - Desenvolvedor Full Stack

## 📄 Licença

MIT License

---

*Projeto desenvolvido como parte da Missão 9 - Microsserviço de Validação de Senha*
