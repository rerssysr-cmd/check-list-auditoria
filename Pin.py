# =====================================================================
# MVP ALIMENTOS - CONSULTORIA E AUDITORIA FISCAL
# Projeto Integrado Multidisciplinar I (PIM I) - UNIP
# =====================================================================

def exibir_cabecalho():
    print("\n" + "="*65)
    print("         MVP ALIMENTOS - SISTEMA DE AUDITORIA PREVENTIVA       ")
    print("                Unidade Inspecionada: Grupo JBS                ")
    print("="*65)

def avaliar_item(pergunta):
    while True:
        resposta = input(f"{pergunta} (S/N): ").strip().upper()
        if resposta in ['S', 'N']:
            return resposta
        print("[ERRO] Entrada inválida! Digite apenas 'S' para Sim ou 'N' para Não.")

def executar_auditoria():
    # Listas para coletar as não-conformidades encontradas
    erros_infra = []
    erros_ambiental = []
    erros_etica = []
    
    # 1. INFRAESTRUTURA COMPUTACIONAL E TIC
    print("\n>>> MÓDULO 1: INFRAESTRUTURA DE TI E TIC <<<")
    if avaliar_item("1.1. Os servidores locais possuem redundância e backup ativo?") == 'N':
        erros_infra.append("Ausência de política de backup automatizado para servidores de produção.")
    if avaliar_item("1.2. A rede local está protegida por firewall e switches gerenciáveis?") == 'N':
        erros_infra.append("Vulnerabilidade na segurança perimetral da rede (falta de firewall ativo).")

    # 2. EDUCAÇÃO AMBIENTAL E SUSTENTABILIDADE
    print("\n>>> MÓDULO 2: GESTÃO AMBIENTAL E SUSTENTABILIDADE <<<")
    if avaliar_item("2.1. O descarte de lixo eletrônico (TIC) segue a logística reversa?") == 'N':
        erros_ambiental.append("Descarte inadequado de componentes de hardware descontinuados.")
    if avaliar_item("2.2. Há monitoramento ativo e tratamento dos efluentes industriais?") == 'N':
        erros_ambiental.append("Risco de contaminação por efluentes sem devido tratamento prévio.")

    # 3. ÉTICA, CIDADANIA E COMPLIANCE
    print("\n>>> MÓDULO 3: ÉTICA, CIDADANIA E COMPLIANCE <<<")
    if avaliar_item("3.1. Todos os colaboradores estão utilizando os EPIs obrigatórios?") == 'N':
        erros_etica.append("Colaboradores atuando em áreas de risco sem Equipamento de Proteção Individual.")
    if avaliar_item("3.2. Os canais de denúncia ética estão acessíveis a todos os setores?") == 'N':
        erros_etica.append("Falta de canais transparentes e visíveis para compliance ético.")

    # PROCESSAMENTO E MÉTRICAS ESTATÍSTICAS
    total_perguntas = 6
    total_erros = len(erros_infra) + len(erros_ambiental) + len(erros_etica)
    total_acertos = total_perguntas - total_erros
    indice_conformidade = (total_acertos / total_perguntas) * 100
    
    # Dicionário para facilitar a repetição e organização das inconformidades
    categorias = {
        "Infraestrutura Computacional": erros_infra,
        "Educação Ambiental": erros_ambiental,
        "Ética e Compliance": erros_etica
    }

    # EXIBIÇÃO DO RELATÓRIO ACADÊMICO / SAÍDA DE DADOS
    print("\n" + "="*65)
    print("                RELATÓRIO PRÉ-FISCALIZAÇÃO MUNICIPAL            ")
    print("="*65)
    print(f"Total de Pontos de Controle Avaliados: {total_perguntas}")
    print(f"Itens em Conformidade (OK)          : {total_acertos}")
    print(f"Itens Não-Conformes (Irregulares)    : {total_erros}")
    print(f"Taxa de Conformidade da Unidade      : {indice_conformidade:.2f}%")
    
    # Estrutura Condicional para tomada de decisão com base nos resultados
    print("\nDIAGNÓSTICO DA CONSULTORIA (MVP ALIMENTOS):")
    if indice_conformidade == 100:
        print("[APROVADO] Unidade totalmente em conformidade para receber a fiscalização oficial.")
    elif indice_conformidade >= 70:
        print("[ATENÇÃO] Risco moderado. Unidade necessita de correções imediatas antes da prefeitura.")
    else:
        print("[ALERTA CRÍTICO] Risco iminente de autuação e multa! Correções obrigatórias.")

    # Exibição detalhada dos erros usando estrutura de repetição
    if total_erros > 0:
        print("\nDETALHAMENTO DAS NÃO-CONFORMIDADES ENCONTRADAS:")
        for setor, lista_erros in categorias.items():
            if len(lista_erros) > 0:
                print(f"\nSetor: {setor}")
                for erro in lista_erros:
                    print(f" -> {erro}")
    print("\n" + "="*65)

# MENU INTERATIVO PRINCIPAL
while True:
    exibir_cabecalho()
    print("1. Iniciar Nova Auditoria Preventiva (JBS)")
    print("2. Encerrar Sistema")
    opcao = input("\nSelecione uma opção: ").strip()
    
    if opcao == '1':
        executar_auditoria()
    elif opcao == '2':
        print("\nFinalizando o MVP AuditSystem v1.0. Sistema encerrado com sucesso.")
        break
    else:
        print("[ERRO] Opção inválida. Tente novamente.")