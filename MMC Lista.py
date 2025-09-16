from typing import List

IDX_NOME = 0
IDX_IDADE = 1
IDX_IMC = 2
IDX_CATEGORIA = 3

def _parse_float_br(valor: str) -> float:
    return float(valor.strip().replace(',', '.'))

def ler_float_positivo(msg: str) -> float:
    while True:
        try:
            v = _parse_float_br(input(msg))
            if v <= 0:
                print('Informe um valor maior que zero.')
                continue
            return v
        except ValueError:
            print('Valor inválido. Use números (ex.: 72.5 ou 72,5).')

def ler_int_positivo(msg: str) -> int:
    while True:
        s = input(msg).strip()
        if s.isdigit() and int(s) > 0:
            return int(s)
        print('Informe um número inteiro maior que zero.')

def classificar_imc(imc: float) -> str:
    if imc < 18.5:
        return 'Magreza'
    elif imc < 25:
        return 'Peso adequado'
    elif imc < 30:
        return 'Sobrepeso'
    elif imc < 35:
        return 'Obesidade grau I'
    elif imc < 40:
        return 'Obesidade grau II'
    else:
        return 'Obesidade grau III'

def coletar_respostas() -> List[List]:
    respostas: List[List] = [] 
    print('--- Coletor de IMC ---')
    while True:
        nome = input('Nome completo: ').strip()
        if not nome:
            print('Nome não pode ficar em branco.')
            continue

        idade = ler_int_positivo('Idade (anos): ')
        peso = ler_float_positivo('Peso (kg): ')
        altura = ler_float_positivo('Altura (m): ')

        imc = peso / (altura ** 2)
        categoria = classificar_imc(imc)

        respostas.append([nome, idade, imc, categoria])

    
        print(f'{nome} - {idade} anos - {categoria};\n')

        cont = input('Deseja cadastrar outro respondente? (s/n): ').strip().lower()
        if not cont.startswith('s'):
            break
        print('')

    return respostas

def resumo(respostas: List[List]) -> None:
    if not respostas:
        print('Nenhum respondente cadastrado.')
        return
    print('\n--- Resumo ---')
    for r in respostas:
        nome = r[IDX_NOME]
        idade = r[IDX_IDADE]
        categoria = r[IDX_CATEGORIA]
        print(f'- {nome} - {idade} anos - {categoria};')

if __name__ == '__main__':
    dados = coletar_respostas()
    resumo(dados)
