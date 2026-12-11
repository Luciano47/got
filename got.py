#!/usr/bin/env python3
"""GOT - Gerenciador Organizado de Tarefas: adicionar, prioridade, concluir, resumo."""
import sys

PRIORIDADES = {"alta": 0, "media": 1, "baixa": 2}


class GerenciadorTarefas:
    def __init__(self):
        self.tarefas = []  # dicts: titulo, prioridade, concluida

    def adicionar(self, titulo, prioridade="media"):
        if prioridade not in PRIORIDADES:
            raise ValueError(f"Prioridade inválida: {prioridade}")
        tarefa = {"titulo": titulo, "prioridade": prioridade, "concluida": False}
        self.tarefas.append(tarefa)
        return tarefa

    def concluir(self, titulo):
        for t in self.tarefas:
            if t["titulo"].lower() == titulo.lower() and not t["concluida"]:
                t["concluida"] = True
                return True
        return False

    def pendentes(self):
        abertas = [t for t in self.tarefas if not t["concluida"]]
        return sorted(abertas, key=lambda t: PRIORIDADES[t["prioridade"]])

    def resumo(self):
        total = len(self.tarefas)
        feitas = sum(1 for t in self.tarefas if t["concluida"])
        return {"total": total, "concluidas": feitas, "pendentes": total - feitas,
                "percentual": (feitas / total * 100) if total else 0.0}


def demo():
    g = GerenciadorTarefas()
    g.adicionar("Estudar Python", "alta")
    g.adicionar("Comprar mantimentos", "media")
    g.adicionar("Organizar a mesa", "baixa")
    g.adicionar("Publicar programa no GitHub", "alta")
    g.concluir("Comprar mantimentos")
    print("=== GOT - Gerenciador Organizado de Tarefas ===")
    print("Pendentes (por prioridade):")
    for t in g.pendentes():
        print(f"  [{t['prioridade']:>5}] {t['titulo']}")
    r = g.resumo()
    print(f"\nResumo: {r['concluidas']}/{r['total']} concluídas ({r['percentual']:.0f}%), "
          f"{r['pendentes']} pendentes")


def teste():
    g = GerenciadorTarefas()
    assert g.resumo()["total"] == 0
    g.adicionar("B", "baixa"); g.adicionar("A", "alta"); g.adicionar("C", "media")
    assert [t["titulo"] for t in g.pendentes()] == ["A", "C", "B"]
    assert g.concluir("a") is True
    assert g.concluir("inexistente") is False
    r = g.resumo()
    assert r["concluidas"] == 1 and r["pendentes"] == 2
    try:
        g.adicionar("X", "urgentissima"); assert False
    except ValueError:
        pass
    print("OK - todos os testes passaram")


if __name__ == "__main__":
    teste() if "--teste" in sys.argv else demo()
