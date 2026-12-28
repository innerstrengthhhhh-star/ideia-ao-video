# Etapa 3 de 11: Narração

Ter uma voz limpa, com volume e tom estáveis do começo ao fim. Ela é o relógio do projeto: tudo é encaixado nela.

**Arquivos que esta etapa entrega:** narracao.wav

## Perguntar à pessoa
**Como vai ser a narração?**
- Minha voz, gravando.
- Voz de IA.
- Apareço na tela: a voz vem da gravação.
- O áudio já está pronto.

**Se for voz de IA: como gerar?**
- Manual, no site do serviço.
- Ligando uma API, para a IA gerar.

**Se for por API: qual serviço?**
- ElevenLabs.
- OpenAI.
- Voz grátis no meu computador.
- Outro.

## O que fazer
1. Faça um teste de 20 a 30 segundos com o gancho e ouça no fone antes de gravar tudo.
2. Grave ou gere o texto inteiro de uma vez, sempre que der. Pedaços separados costumam mudar de tom.
3. Se errar gravando, faça uma pausa e repita a frase inteira. Isso deixa o corte fácil.
4. Salve em WAV e guarde o original sem mexer.
5. Ouça do começo ao fim e anote frases com tom, volume ou pronúncia diferentes.

## Como conduzir
- Quando a pessoa aparece na tela, o áudio da gravação é a narração: guarde o vídeo original em Brutos, extraia narracao.wav dele e não troque a voz. Se ela ainda for gravar, peça câmera firme, luz de frente e o vídeo inteiro de uma vez.
- Confira o arquivo com ffprobe e volumedetect: duração, erros de leitura e pico.
- A pessoa precisa ouvir e aprovar a voz antes da próxima etapa.

## Regras de ofício
- Gravando: quarto com cortina, cama ou roupas ajuda a tirar o eco; microfone a um palmo da boca, um pouco de lado.
- O volume nunca pode encostar no máximo (0 dB). Som estourado não tem conserto.
- Voz por IA: gere duas versões completas e escolha a mais estável.
- Emendas de voz vão no meio do maior silêncio disponível.

## Erros a evitar
- Descobrir uma frase com tom estranho depois do vídeo editado: regravar muda todos os tempos.
- Gravar já com música junto.

## Só avançar quando
- [ ] A narração foi ouvida inteira.
- [ ] Nenhum trecho está estourado, cortado ou com tom muito diferente.

## Sub-etapas
Faça uma de cada vez. Anote cada escolha em `Trabalho/estado.md`.

### 3.1 Escolher o jeito
- **Minha voz:** vá para 3.2.
- **Voz de IA:** vá para 3.3.
- **Apareço na tela:** extraia o áudio da gravação e vá para 3.6.
- **O áudio já está pronto:** copie para a pasta do vídeo e vá para 3.6.

### 3.2 Gravar a própria voz
Teste 30 segundos com o gancho, ouça no fone e só então grave tudo. Depois vá para 3.6.

### 3.3 Manual ou por API?
- **Manual:** a pessoa gera no site do serviço que ela usa. Entregue o roteiro pronto para colar, em blocos se o site tiver limite, peça para baixar o áudio na pasta do vídeo e vá para 3.6.
- **Por API:** você gera o áudio. Vá para 3.4.

### 3.4 Ligar a API
Pergunte o serviço: ElevenLabs, OpenAI, uma voz grátis rodando no computador (sem chave) ou outro.

1. Consulte a documentação oficial atual do serviço antes de escrever o script. Não use endereço, modelo ou preço de memória.
2. **A chave nunca vai no chat.** Peça para a pessoa criar no site do serviço e guardar ela mesma na variável de ambiente (`ELEVENLABS_API_KEY`, `OPENAI_API_KEY` ou a do serviço) ou num arquivo `.env` na pasta do vídeo.
3. Não mostre a chave na tela, não grave a chave em script, anotação ou no estado, e coloque `.env` no `.gitignore` se a pasta usar git.
4. Confira se a chave funciona com uma chamada que não gasta crédito, como listar as vozes. Se não funcionar, diga o erro.
5. Instalar pacote novo também pede o "sim".

### 3.5 Escolher a voz e gerar
1. Ofereça poucas vozes em português e gere o gancho com 2 ou 3 delas. A pessoa escolhe ouvindo.
2. Antes de gerar tudo, informe quantos caracteres tem o roteiro, o custo estimado pelo preço atual e peça o "sim".
3. Gere em blocos por parágrafo, com a mesma voz e os mesmos ajustes, e junte. Se um trecho sair ruim, refaça só ele e avise o custo.
4. Anote serviço, voz, modelo e ajustes em `Trabalho/estado.md`, para repetir nos próximos vídeos.
5. Clonar voz, só a da própria pessoa ou com autorização de quem é dono dela.

### 3.6 Conferir e aprovar
Salve como `narracao.wav`, confira com ffprobe e volumedetect e espere a pessoa ouvir inteira e aprovar.
