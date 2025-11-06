"""
Script para conectar ao banco de dados Firebird
Requer: pip install fdb
"""

import fdb

# Configurações de conexão - AJUSTE CONFORME SEU BANCO
CONFIG = {
    'host': 'localhost',           # IP ou hostname do servidor
    'port': 3050,                   # Porta padrão do Firebird
    'database': 'C:/caminho/para/seu/banco.fdb',  # Caminho do arquivo .fdb
    'user': 'SYSDBA',              # Usuário padrão
    'password': 'masterkey',        # Senha padrão
    'charset': 'UTF8'               # Charset (UTF8, WIN1252, etc)
}

def conectar_firebird():
    """
    Conecta ao banco de dados Firebird
    """
    try:
        # Monta a string de conexão
        dsn = f"{CONFIG['host']}/{CONFIG['port']}:{CONFIG['database']}"
        
        # Conecta ao banco
        conn = fdb.connect(
            dsn=dsn,
            user=CONFIG['user'],
            password=CONFIG['password'],
            charset=CONFIG['charset']
        )
        
        print("✅ Conexão estabelecida com sucesso!")
        return conn
        
    except fdb.Error as e:
        print(f"❌ Erro ao conectar ao Firebird: {e}")
        return None
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return None

def testar_consulta(conn):
    """
    Testa uma consulta simples no banco
    """
    try:
        cursor = conn.cursor()
        
        # Exemplo de consulta - ajuste conforme suas tabelas
        cursor.execute("SELECT COUNT(*) FROM RDB$DATABASE")
        resultado = cursor.fetchone()
        
        print(f"✅ Consulta executada com sucesso!")
        print(f"Resultado: {resultado[0]}")
        
        cursor.close()
        
    except Exception as e:
        print(f"❌ Erro ao executar consulta: {e}")

def listar_tabelas(conn):
    """
    Lista todas as tabelas do banco
    """
    try:
        cursor = conn.cursor()
        
        # Consulta para listar tabelas
        query = """
        SELECT RDB$RELATION_NAME 
        FROM RDB$RELATIONS 
        WHERE RDB$SYSTEM_FLAG = 0 
        AND RDB$RELATION_TYPE = 0
        ORDER BY RDB$RELATION_NAME
        """
        
        cursor.execute(query)
        tabelas = cursor.fetchall()
        
        print("\n📋 Tabelas encontradas:")
        for tabela in tabelas:
            nome = tabela[0].strip() if tabela[0] else ""
            if nome:
                print(f"  - {nome}")
        
        cursor.close()
        
    except Exception as e:
        print(f"❌ Erro ao listar tabelas: {e}")

def main():
    """
    Função principal
    """
    print("=" * 50)
    print("🔌 Conectando ao Firebird...")
    print("=" * 50)
    
    # Conecta ao banco
    conn = conectar_firebird()
    
    if conn:
        # Testa uma consulta simples
        testar_consulta(conn)
        
        # Lista as tabelas
        listar_tabelas(conn)
        
        # Fecha a conexão
        conn.close()
        print("\n✅ Conexão fechada com sucesso!")
    else:
        print("\n❌ Não foi possível conectar ao banco.")
        print("\n💡 Dicas:")
        print("  1. Verifique se o Firebird está instalado e rodando")
        print("  2. Confirme os dados de conexão (host, porta, caminho do banco)")
        print("  3. Verifique usuário e senha")
        print("  4. Certifique-se de que o arquivo .fdb existe e está acessível")

if __name__ == "__main__":
    main()

