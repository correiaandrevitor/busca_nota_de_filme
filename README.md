📽️ Buscador de Notas de Filmes (IMDb)
📋 Descrição
Este script Python permite consultar a nota IMDb de qualquer filme de forma simples e rápida. Utilize a API gratuita do OMDB (1000 requisições/dia) para buscar informações específicas diretamente do banco de dados do IMDb.

✨ Funcionalidades
✅ Busca por nome do filme via input do usuário
✅ Exibir nota IMDb (ex: 8.2/10)
✅ Tratamento de erros para filmes não encontrados
✅ Interface simples sem terminal

# Executar
pegar_nota_de_filme()
🔍 Como
Entrada : Usuário digita o nome do filme
URL : Monta URL da API OMDB com espaços convertidos para+
Solicitação : Faça GET na API
Resposta :
Se Response: "True"→ ExibirimdbRating
Se Response: "False"→ Filme não encontrado
⚠️ Limitações
1000 requisições/dia (API gratuita)
Apenas título (sem busca por ano/ator)
Cache local do Sem
Dependente da internet
🚀 Melhoresias Poss
✅ [ ] Salvar histórico de consultas
✅ [ ] Busca por ano/ator
✅ [ ] Interface gráfica (tkinter)
✅ [ ] Cache local (SQLite)
✅ [ ] Top 250 IMDb
✅ [ ] Comparar múltiplos filmes

📞 Sup
API : omdbapi.com
Documentação : Documentação OMDB
Issues : Crie um issue neste repositório

📄 Licença
Licença MIT - Use gratuitamente! 🎉
