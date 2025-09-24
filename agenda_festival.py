# Agenda inicial de artistas
agenda = ["Banda Alpha", "DJ Sonic", "MC Flow", "Trio Harmonia", "Orquestra Luz"]

print("Agenda original:", agenda)

# Suponha que o artista "MC Flow" (índice 2) cancelou
cancelado = "MC Flow"
indice = agenda.index(cancelado)

# Remove o artista cancelado
agenda.pop(indice)

# Adiciona o novo artista na mesma posição
novo_artista = "DJ Aurora"
agenda.insert(indice, novo_artista)

print("Agenda atualizada:", agenda)
