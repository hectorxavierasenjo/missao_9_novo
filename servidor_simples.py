#!/usr/bin/env python3
"""
Servidor HTTP simples para servir a página frontend e API
Usa apenas bibliotecas padrão do Python (sem dependências externas)
"""

import http.server
import socketserver
import json
import re
import urllib.parse
import os
from datetime import datetime

class APIHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        """Manipula requisições GET"""
        if self.path == '/':
            # Servir a página principal
            self.serve_file('index.html')
        elif self.path == '/health':
            # Endpoint de health check
            self.send_health_response()
        else:
            self.send_error(404, "Página não encontrada")
    
    def do_POST(self):
        """Manipula requisições POST"""
        if self.path == '/validar-senha':
            self.handle_password_validation()
        else:
            self.send_error(404, "Endpoint não encontrado")
    
    def serve_file(self, filename):
        """Serve arquivos estáticos"""
        try:
            if os.path.exists(filename):
                with open(filename, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                self.send_response(200)
                self.send_header('Content-type', 'text/html; charset=utf-8')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(content.encode('utf-8'))
            else:
                self.send_error(404, f"Arquivo {filename} não encontrado")
        except Exception as e:
            self.send_error(500, f"Erro ao servir arquivo: {str(e)}")
    
    def send_health_response(self):
        """Envia resposta de health check"""
        response = {
            'status': 'OK',
            'message': 'API de validação de senha está funcionando',
            'timestamp': datetime.now().isoformat(),
            'versao': 'Python/HTTP'
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))
    
    def handle_password_validation(self):
        """Manipula validação de senha"""
        try:
            # Ler dados da requisição
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            # Parse JSON
            data = json.loads(post_data.decode('utf-8'))
            senha = data.get('senha', '')
            
            # Validar senha
            resultado = self.validar_senha(senha)
            
            # Enviar resposta
            self.send_response(200)
            self.send_header('Content-type', 'application/json; charset=utf-8')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(resultado, ensure_ascii=False).encode('utf-8'))
            
        except json.JSONDecodeError:
            self.send_error_response('Dados JSON inválidos')
        except Exception as e:
            self.send_error_response(f'Erro interno: {str(e)}')
    
    def validar_senha(self, senha):
        """Valida senha usando regex (Desafio Bônus)"""
        erros = []
        
        # Verificar se a senha foi fornecida
        if not senha:
            return {
                'valida': False,
                'erros': ['A senha é obrigatória']
            }
        
        # Regra 1: Mínimo de 8 caracteres
        if len(senha) < 8:
            erros.append("A senha precisa ter no mínimo 8 caracteres")
        
        # Regra 2: Pelo menos 1 letra maiúscula (usando regex)
        if not re.search(r'[A-Z]', senha):
            erros.append("A senha precisa ter pelo menos 1 letra maiúscula")
        
        # Regra 3: Pelo menos 1 número (usando regex)
        if not re.search(r'\d', senha):
            erros.append("A senha precisa ter pelo menos 1 número")
        
        # Regra 4: Pelo menos 1 caractere especial (usando regex)
        if not re.search(r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>\/?]', senha):
            erros.append("A senha precisa ter pelo menos 1 caractere especial (!@#$%^&*)")
        
        return {
            'valida': len(erros) == 0,
            'erros': erros
        }
    
    def send_error_response(self, message):
        """Envia resposta de erro"""
        response = {
            'valida': False,
            'erros': [message]
        }
        
        self.send_response(400)
        self.send_header('Content-type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(response, ensure_ascii=False).encode('utf-8'))
    
    def log_message(self, format, *args):
        """Personaliza logs do servidor"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {format % args}")

def main():
    PORT = 3000
    
    print("🚀 Iniciando servidor de validação de senha...")
    print(f"📡 Servidor rodando em: http://localhost:{PORT}")
    print(f"🌐 Frontend: http://localhost:{PORT}")
    print(f"🔧 API: http://localhost:{PORT}/validar-senha")
    print(f"🏥 Health: http://localhost:{PORT}/health")
    print("=" * 50)
    print("Pressione Ctrl+C para parar o servidor")
    print("=" * 50)
    
    try:
        with socketserver.TCPServer(("", PORT), APIHandler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Servidor parado pelo usuário")
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"❌ Erro: Porta {PORT} já está em uso")
            print("   Tente fechar outros servidores ou usar uma porta diferente")
        else:
            print(f"❌ Erro ao iniciar servidor: {e}")

if __name__ == "__main__":
    main()
