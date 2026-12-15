# import bcrypt

# def gerar_hash(senha_em_texto_puro: str) -> str:
#     # 1. Converte a senha de str para bytes
#     senha_bytes = senha_em_texto_puro.encode('utf-8')
    
#     # 2. Gera o salt (fator de custo padrão = 12)
#     salt = bcrypt.gensalt(rounds=12)
    
#     # 3. Gera a hash em bytes
#     hash_bytes = bcrypt.hashpw(senha_bytes, salt)
    
#     # 4. Decodifica para string para poder salvar no banco de dados
#     return hash_bytes.decode('utf-8')

# def verificar_senha(senha_digitada: str, hash_salva: str) -> bool:
#     senha_bytes = senha_digitada.encode('utf-8')
#     hash_bytes = hash_salva.encode('utf-8')
    
#     # Verifica se a senha corresponde ao hash
#     return bcrypt.checkpw(senha_bytes, hash_bytes)

# senhas = {
#     "financeiro": "FinRdf@2026",
#     "estoque": "EstRdf@2026",
#     "callcenter": "CallRdf@2026",
#     "infraestrutura": "InfraRdf@2026",
#     "wireless": "WirRdf@2026",
#     "agendamento": "AgendRdf@2026"
# }

# print("=== HASHES GERADOS COM BCRYPT NATIVO ===")
# for setor, senha in senhas.items():
#     hash_gerado = gerar_hash(senha)
#     print(f"Setor: {setor}")
#     print(f"Senha original: {senha}")
#     print(f"Hash Bcrypt: {hash_gerado}\n")