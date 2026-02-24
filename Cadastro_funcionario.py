nome = ' John'
sobrenome = 'Doe' 
nome_completo = nome + (' ') + sobrenome
idade = 28
experiencia = 5
cargo = 'Analista_de_dados'
salario = 7.500 
funcionário = 'DEV-2026-JD-001'
funcionário_info = f''' 
Funcionário: {nome_completo } 
// Idade: {idade} 
// Cargo: {cargo} 
// Salário: {salario} '''

print( funcionário_info) 
print(f'''
{funcionário[:3]}, 
{funcionário [4:7]},
{funcionário [9:11]},
{funcionário [-3:]}'''
)