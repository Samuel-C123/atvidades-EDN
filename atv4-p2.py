notas = []


quantidade_alunos = int(input("Digite o número de alunos: "))


for i in range(quantidade_alunos):
    nota = float(input(f"Digite a nota do aluno {i + 1}: "))
    notas.append(nota)


media_turma = sum(notas) / len(notas)


print("\nNotas registradas:")
for i, nota in enumerate(notas, start=1):
    print(f"Aluno {i}: {nota}")

print(f"\nMédia da turma: {media_turma:.2f}")
