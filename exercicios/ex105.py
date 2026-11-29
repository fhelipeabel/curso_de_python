def notas(*notas, sit=False):
    """
    -> Organiza as notas, trazendo uma análise simples de dados
    :param notas: uma ou mais notas dos alunos (aceita várias)
    :param sit: valor opcional, indicando se deve ou não adicionar a situação.
    :return: dicionário com várias informações sobre a situação da turma.
    """
    grade = dict()
    grade["total"] = len(notas)
    grade["maior"] = max(notas)
    grade["menor"] = min(notas)
    grade["média"] = sum(notas) / grade["total"]
    if sit:
        if grade["média"] < 5.5:
            grade["situação"] = "RUIM"
        elif 5.5 <= grade["média"] < 7:
            grade["situação"] = "razoável"
        elif 7 <= grade["média"] < 9:
            grade["situação"] = "bom"
        else:
            grade["situação"] = "EXCELENTE"
    return grade


# Programa Principal
resp = notas(9.0, 9.5, 10, 8.5, sit=True)
print(resp)
help(notas)