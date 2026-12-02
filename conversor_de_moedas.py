import json
import urllib.request
import urllib.error


# URLs da API gratuita
URLS_MOEDAS = [
    "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies.min.json",
    "https://latest.currency-api.pages.dev/v1/currencies.min.json",
]

URLS_TAXAS = [
    "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/{codigo}.min.json",
    "https://latest.currency-api.pages.dev/v1/currencies/{codigo}.min.json",
]


def buscar_json(urls: list[str]) -> dict:

    headers = {"User-Agent": "Mozilla/5.0"}

    for url in urls:
        try:
            requisicao = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(requisicao, timeout=10) as resposta:
                dados = resposta.read().decode("utf-8")
                return json.loads(dados)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            continue

    raise ConnectionError("Não foi possível conectar aos servidores de cotação.")


def carregar_moedas() -> dict[str, str]:

    return buscar_json(URLS_MOEDAS)


def obter_taxas(moeda_base: str) -> tuple[str, dict[str, float]]:

    codigo = moeda_base.lower()
    urls_formatadas = [url.format(codigo=codigo) for url in URLS_TAXAS]
    dados = buscar_json(urls_formatadas)

    data_atualizacao = dados.get("date", "desconhecida")
    taxas = dados.get(codigo, {})
    return data_atualizacao, taxas


def converter_valor(valor: float, moeda_destino: str, taxas: dict[str, float]) -> float:

    destino = moeda_destino.lower()
    if destino not in taxas:
        raise ValueError(f"Moeda de destino '{moeda_destino.upper()}' não encontrada.")

    return valor * taxas[destino]


def formatar_valor(valor: float) -> str:

    if 0 < valor < 0.01:
        return f"{valor:.8f}"
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def ler_valor_numerico() -> float:

    while True:
        entrada = input("Digite o valor a converter: ").strip().replace(",", ".")
        try:
            valor = float(entrada)
            if valor <= 0:
                print("Erro: digite um valor maior que zero.")
                continue
            return valor
        except ValueError:
            print("Erro: valor inválido. Digite apenas números (ex: 100 ou 50.25).")


def listar_moedas(moedas: dict[str, str]) -> None:

    filtro = input("Digite parte do código ou nome para filtrar (ou Enter para ver todas): ").strip().lower()
    encontradas = 0

    print("\n--- Moedas Disponíveis ---")
    for codigo, nome in sorted(moedas.items()):
        if not filtro or filtro in codigo.lower() or filtro in nome.lower():
            print(f"{codigo.upper():<8} -> {nome}")
            encontradas += 1

    if encontradas == 0:
        print("Nenhuma moeda encontrada com esse filtro.")
    else:
        print(f"\nTotal exibido: {encontradas} moeda(s).")


def executar_conversao(moedas: dict[str, str], cache_taxas: dict) -> None:

    origem = input("Moeda de origem (ex: BRL, USD, EUR, BTC): ").strip().lower()
    if origem not in moedas:
        print(f"Erro: moeda '{origem.upper()}' não existe na base de dados.")
        return

    destino = input("Moeda de destino (ex: USD, BRL, JPY, ETH): ").strip().lower()
    if destino not in moedas:
        print(f"Erro: moeda '{destino.upper()}' não existe na base de dados.")
        return

    valor = ler_valor_numerico()

    # Usa um cache simples em memória para não repetir requisições da mesma moeda base
    if origem not in cache_taxas:
        print("Buscando cotações atualizadas...")
        cache_taxas[origem] = obter_taxas(origem)

    data_cotacao, taxas = cache_taxas[origem]
    resultado = converter_valor(valor, destino, taxas)

    print("\n=== Resultado da Conversão ===")
    print(f"Data da cotação: {data_cotacao}")
    print(f"{formatar_valor(valor)} {origem.upper()} ({moedas[origem]})")
    print(f"= {formatar_valor(resultado)} {destino.upper()} ({moedas[destino]})")
    print("==============================\n")


def main() -> None:

    print("Inicializando conversor de moedas...")
    try:
        moedas = carregar_moedas()
    except ConnectionError as erro:
        print(f"Falha ao iniciar o sistema: {erro}")
        print("Verifique sua conexão com a internet e tente novamente.")
        return

    cache_taxas = {}
    print(f"Sistema pronto! {len(moedas)} moedas carregadas.\n")

    while True:
        print("====== CONVERSOR DE MOEDAS ======")
        print("1 - Converter moeda")
        print("2 - Listar / Buscar moedas")
        print("3 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            try:
                executar_conversao(moedas, cache_taxas)
            except (ConnectionError, ValueError) as erro:
                print(f"Erro na conversão: {erro}\n")
        elif opcao == "2":
            listar_moedas(moedas)
            print()
        elif opcao == "3":
            print("Encerrando o conversor. Até mais!")
            break
        else:
            print("Opção inválida. Escolha 1, 2 ou 3.\n")


if __name__ == "__main__":
    main()