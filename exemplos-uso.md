# 📋 Exemplos de Uso da API

## 🧪 Casos de Teste

### ✅ Senha Válida

**Request:**
```bash
curl -X POST http://localhost:3000/validar-senha \
  -H "Content-Type: application/json" \
  -d '{"senha": "MinhaSenh@123"}'
```

**Response:**
```json
{
  "valida": true
}
```

### ❌ Senha Inválida - Múltiplos Erros

**Request:**
```bash
curl -X POST http://localhost:3000/validar-senha \
  -H "Content-Type: application/json" \
  -d '{"senha": "abc"}'
```

**Response:**
```json
{
  "valida": false,
  "erros": [
    "A senha precisa ter no mínimo 8 caracteres",
    "A senha precisa ter pelo menos 1 letra maiúscula",
    "A senha precisa ter pelo menos 1 número",
    "A senha precisa ter pelo menos 1 caractere especial (!@#$%^&*)"
  ]
}
```

### ❌ Senha Inválida - Sem Maiúscula

**Request:**
```bash
curl -X POST http://localhost:3000/validar-senha \
  -H "Content-Type: application/json" \
  -d '{"senha": "minhasenha123!"}'
```

**Response:**
```json
{
  "valida": false,
  "erros": [
    "A senha precisa ter pelo menos 1 letra maiúscula"
  ]
}
```

### ❌ Senha Inválida - Sem Número

**Request:**
```bash
curl -X POST http://localhost:3000/validar-senha \
  -H "Content-Type: application/json" \
  -d '{"senha": "MinhaSenha!"}'
```

**Response:**
```json
{
  "valida": false,
  "erros": [
    "A senha precisa ter pelo menos 1 número"
  ]
}
```

### ❌ Senha Inválida - Sem Caractere Especial

**Request:**
```bash
curl -X POST http://localhost:3000/validar-senha \
  -H "Content-Type: application/json" \
  -d '{"senha": "MinhaSenha123"}'
```

**Response:**
```json
{
  "valida": false,
  "erros": [
    "A senha precisa ter pelo menos 1 caractere especial (!@#$%^&*)"
  ]
}
```

### ❌ Senha Inválida - Muito Curta

**Request:**
```bash
curl -X POST http://localhost:3000/validar-senha \
  -H "Content-Type: application/json" \
  -d '{"senha": "Abc1!"}'
```

**Response:**
```json
{
  "valida": false,
  "erros": [
    "A senha precisa ter no mínimo 8 caracteres"
  ]
}
```

## 🖼️ Screenshots para Documentação

### 1. Senha Válida
```
POST /validar-senha
{
  "senha": "MinhaSenh@123"
}

Response: 200 OK
{
  "valida": true
}
```

### 2. Senha Inválida
```
POST /validar-senha
{
  "senha": "abc"
}

Response: 200 OK
{
  "valida": false,
  "erros": [
    "A senha precisa ter no mínimo 8 caracteres",
    "A senha precisa ter pelo menos 1 letra maiúscula",
    "A senha precisa ter pelo menos 1 número",
    "A senha precisa ter pelo menos 1 caractere especial (!@#$%^&*)"
  ]
}
```

## 🧪 Testando com JavaScript (Frontend)

```javascript
// Função para testar a API
async function testarValidacaoSenha(senha) {
  try {
    const response = await fetch('http://localhost:3000/validar-senha', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ senha: senha })
    });
    
    const resultado = await response.json();
    console.log('Resultado:', resultado);
    return resultado;
  } catch (error) {
    console.error('Erro:', error);
  }
}

// Exemplos de uso
testarValidacaoSenha('MinhaSenh@123'); // Válida
testarValidacaoSenha('abc'); // Inválida
```

## 🐍 Testando com Python

```python
import requests

def testar_senha(senha):
    response = requests.post(
        'http://localhost:3000/validar-senha',
        json={'senha': senha}
    )
    return response.json()

# Exemplos
print(testar_senha('MinhaSenh@123'))  # {'valida': True}
print(testar_senha('abc'))  # {'valida': False, 'erros': [...]}
```
