"""Nova funcionalidade do projeto: cálculo de produtividade por talhão."""


def produtividade_por_hectare(colheita_kg, area_hectares):
    """Retorna a produtividade em kg por hectare."""
    if area_hectares <= 0:
        raise ValueError("A área deve ser maior que zero.")
    return colheita_kg / area_hectares


if __name__ == "__main__":
    print(produtividade_por_hectare(12000, 4))
