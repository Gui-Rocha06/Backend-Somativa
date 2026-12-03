from django.core.management.base import BaseCommand

from produtos.models import Filme

FILMES_INICIAIS = [
    {
        "titulo": "Interestelar",
        "sinopse": (
            "Um grupo de exploradores espaciais viaja através de um buraco de minhoca "
            "no espaço na tentativa de garantir a sobrevivência da humanidade."
        ),
        "genero": "Ficção Científica",
        "ano_lancamento": 2014,
        "imagem": "https://image.tmdb.org/t/p/w500/nCbkOyOMTEwlEV0LtCOvCnwEONA.jpg",
    },
    {
        "titulo": "Matrix",
        "sinopse": (
            "Um programador descobre que a realidade em que vive é uma simulação criada "
            "por máquinas e se junta a uma rebelião para libertar a humanidade."
        ),
        "genero": "Ficção Científica",
        "ano_lancamento": 1999,
        "imagem": "https://image.tmdb.org/t/p/w500/lDqMDI3xpbB9UQRyeXfei0MXhqb.jpg",
    },
    {
        "titulo": "A Origem",
        "sinopse": (
            "Um ladrão especializado em extrair segredos do subconsciente durante o estado "
            "de sonho recebe a missão inversa: implantar uma ideia na mente de um alvo."
        ),
        "genero": "Suspense",
        "ano_lancamento": 2010,
        "imagem": "https://image.tmdb.org/t/p/w500/9e3Dz7aCANy5aRUQF745uvr0e1V.jpg",
    },
    {
        "titulo": "O Poderoso Chefão",
        "sinopse": (
            "O patriarca de uma dinastia do crime organizado transfere o controle de seu "
            "império clandestino para seu filho mais novo relutante."
        ),
        "genero": "Drama",
        "ano_lancamento": 1972,
        "imagem": "https://image.tmdb.org/t/p/w500/oJagOzBu9Rdd9BrciseCm3U3MCU.jpg",
    },
    {
        "titulo": "Batman: O Cavaleiro das Trevas",
        "sinopse": (
            "Com a ajuda de aliados em Gotham, Batman enfrenta o caos provocado pelo Coringa, "
            "um gênio criminoso que testa os limites morais do herói."
        ),
        "genero": "Ação",
        "ano_lancamento": 2008,
        "imagem": "https://image.tmdb.org/t/p/w500/iGZX91hBCs9e7610574j720d9hA.jpg",
    },
    {
        "titulo": "Cidade de Deus",
        "sinopse": (
            "Na periferia do Rio de Janeiro, dois jovens seguem caminhos opostos enquanto "
            "acompanham a ascensão do crime organizado entre as décadas de 1960 e 1980."
        ),
        "genero": "Drama",
        "ano_lancamento": 2002,
        "imagem": "https://image.tmdb.org/t/p/w500/k7eYdWvhYQyRQoU2TB2A2Xu2TfD.jpg",
    },
    {
        "titulo": "Parasita",
        "sinopse": (
            "Uma família desempregada se infiltra gradualmente na rotina de uma família "
            "rica, desencadeando uma cadeia de acontecimentos imprevisíveis."
        ),
        "genero": "Suspense",
        "ano_lancamento": 2019,
        "imagem": "https://image.tmdb.org/t/p/w500/igw938inb6Fy0YVcwIyxQ7Lu5FO.jpg",
    },
    {
        "titulo": "Homem-Aranha no Aranhaverso",
        "sinopse": (
            "O adolescente Miles Morales se torna o Homem-Aranha de sua realidade e cruza o "
            "caminho de outros heróis aracnídeos de dimensões paralelas."
        ),
        "genero": "Animação",
        "ano_lancamento": 2018,
        "imagem": "https://image.tmdb.org/t/p/w500/ejfbq3e846b8w7p5qQ5aG3k5K1O.jpg",
    },
    {
        "titulo": "Gladiador",
        "sinopse": (
            "Traído por um imperador corrupto, um respeitado general romano é reduzido à "
            "escravidão e luta nas arenas em busca de justiça."
        ),
        "genero": "Ação",
        "ano_lancamento": 2000,
        "imagem": "https://image.tmdb.org/t/p/w500/ty8TGRuvJLPUmAR1H1nRIsgwvim.jpg",
    },
    {
        "titulo": "De Volta para o Futuro",
        "sinopse": (
            "Um adolescente viaja acidentalmente no tempo para 1955 em um DeLorean modificado "
            "e precisa garantir que seus pais se apaixonem para existir no futuro."
        ),
        "genero": "Aventura",
        "ano_lancamento": 1985,
        "imagem": "https://image.tmdb.org/t/p/w500/5x3e8P7c7M2rW2d2u5fS9qM3hB8.jpg",
    },
    {
        "titulo": "O Auto da Compadecida",
        "sinopse": (
            "As aventuras dos nordestinos João Grilo e Chicó no sertão da Paraíba enquanto "
            "enfrentam poderosos locais e o temido cangaceiro Severino."
        ),
        "genero": "Comédia",
        "ano_lancamento": 2000,
        "imagem": "https://image.tmdb.org/t/p/w500/m8eFedsS7vQCZ18BS8njn6313yG.jpg",
    },
    # Filmes do catálogo ViceFlix (mesmos dados do JSON usado pelo frontend)
    {
        "titulo": "A Viagem de Chihiro",
        "sinopse": (
            "Durante a mudança de sua família, Chihiro entra em um mundo mágico governado "
            "por espíritos e precisa trabalhar em uma casa de banhos para libertar seus pais."
        ),
        "genero": "Animação",
        "ano_lancamento": 2004,
        "imagem": "https://br.web.img3.acsta.net/pictures/210/527/21052756_20131024195513383.jpg",
        "duracao": "2 horas",
        "nota": 5,
    },
    {
        "titulo": "Ponyo",
        "sinopse": (
            "Uma peixinha dourada que sonha em ser humana faz amizade com o pequeno Sosuke "
            "e desequilibra a harmonia entre o mar e a terra."
        ),
        "genero": "Animação",
        "ano_lancamento": 2006,
        "imagem": "https://m.media-amazon.com/images/I/61ry7KsRfIS._AC_SL1000_.jpg",
        "duracao": "2.3 horas",
        "nota": 3,
    },
    {
        "titulo": "Homem de ferro 3",
        "sinopse": (
            "Tony Stark enfrenta o misterioso Mandarim e precisa reconstruir sua vida "
            "e sua armadura depois de perder tudo."
        ),
        "genero": "Ação",
        "ano_lancamento": 2015,
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSFplKhdTvQOaI5KtsUcPvYEMP6IIyZaLF7-mSPh0klgA&s=10",
        "duracao": "3 horas",
        "nota": 5,
    },
    {
        "titulo": "Vingadores",
        "sinopse": (
            "Nick Fury reúne os maiores heróis da Terra para impedir que Loki e um exército "
            "alienígena dominem o planeta."
        ),
        "genero": "Ação",
        "ano_lancamento": 2012,
        "imagem": "https://br.web.img3.acsta.net/c_310_420/medias/nmedia/18/89/43/82/20052140.jpg",
        "duracao": "3 horas",
        "nota": 5,
    },
    {
        "titulo": "Eu sou o Rocky",
        "sinopse": (
            "A trajetória de superação por trás de um dos maiores ícones do boxe no cinema, "
            "dos primeiros treinos até a luta da sua vida."
        ),
        "genero": "Drama",
        "ano_lancamento": 2026,
        "imagem": "https://ingresso-a.akamaihd.net/prd/img/movie/eu-sou-o-rocky/95f4371b-f598-41f3-a856-37dcff07c18a.webp",
        "duracao": "2,8 horas",
        "nota": 5,
    },
    {
        "titulo": "A Forja",
        "sinopse": (
            "Um jovem sem rumo após o ensino médio recebe a mentoria de um empresário cristão "
            "e descobre propósito, disciplina e fé."
        ),
        "genero": "Drama",
        "ano_lancamento": 2024,
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSjPPkghzoLA4691JFOnB1ep4Mt4C_EG6cuLdD-cDJDEQ&s",
        "duracao": "2 horas",
        "nota": 5,
    },
    {
        "titulo": "Velozes e Furiosos 10",
        "sinopse": (
            "Dom Toretto e sua família enfrentam Dante, um inimigo movido por vingança "
            "que quer destruir tudo o que Dom ama."
        ),
        "genero": "Ação",
        "ano_lancamento": 2023,
        "imagem": "https://br.web.img2.acsta.net/pictures/23/05/16/22/53/0156803.jpg",
        "duracao": "3 horas",
        "nota": 5,
    },
]


class Command(BaseCommand):
    help = "Popula o catálogo inicial de filmes do MangeFlix."

    def handle(self, *args, **options):
        criados = 0
        atualizados = 0

        for dados in FILMES_INICIAIS:
            _, criado = Filme.objects.update_or_create(
                titulo=dados["titulo"],
                ano_lancamento=dados["ano_lancamento"],
                defaults={
                    "sinopse": dados["sinopse"],
                    "genero": dados["genero"],
                    "imagem": dados["imagem"],
                    "duracao": dados.get("duracao", ""),
                    "nota": dados.get("nota"),
                },
            )
            if criado:
                criados += 1
            else:
                atualizados += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Carga de filmes concluída: {criados} criado(s), {atualizados} atualizado(s)."
            )
        )
