import matplotlib.pyplot as plt

# Dados da campanha
rewards = ['100 Coins', '300 Coins', '1,000 Coins']
quantities = [23, 2, 1]

# Cálculo das probabilidades
total = sum(quantities)
probabilities = [(q / total) * 100 for q in quantities]

# Criar gráfico de barras
plt.figure(figsize=(8, 5))
plt.bar(rewards, probabilities)

# Labels e título
plt.ylabel('Probability (%)')
plt.title('Gold Ticket Rewards Probability')

# Mostrar valores em cima das barras
for i, value in enumerate(probabilities):
    plt.text(i, value + 0.5, f'{value:.1f}%', ha='center')

# Ajustes finais
plt.ylim(0, 100)
plt.tight_layout()

# Salvar imagem
plt.savefig('gold_ticket_probability.png', dpi=300)
plt.show()
