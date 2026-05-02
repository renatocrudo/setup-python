import os

# Instale o pacote python-dotenv
# Siga as instruções no readme.md
from dotenv import load_dotenv

# Essa função sempre deve ser executada antes do import dos modulos
load_dotenv()


def my_function(x: int, y: int) -> int:
    return x + y


def run_from_script() -> None:
    # testando as variaveis de ambiente
    greetings = os.getenv("GREETINGS", "Not Working. Read the README.md")
    print("Check dotenv:", greetings)

    # Seguimos com o programa
    my_result = my_function(1, 2)
    print(f"The result is {my_result}")


if __name__ == "__main__":
    run_from_script()
