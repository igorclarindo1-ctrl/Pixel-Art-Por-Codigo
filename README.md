# Pixel Art por Código

Skill para criar pixel art original em resolução nativa com matrizes de caracteres e paletas indexadas. Inclui fluxos para personagens, ambientes, animação, efeitos e arte procedural em diferentes perspectivas.

## Usar no Claude

- **Claude Code:** copie este repositório para `~/.claude/skills/pixel-art-por-codigo/`. O `SKILL.md` deve ficar na raiz da pasta, ao lado de `scripts/`, `references/` e `assets/`.
- **Claude na web:** compacte os arquivos dentro de uma pasta chamada `pixel-art-por-codigo` e carregue o ZIP na área de Skills ou Plugins da conta.

Exemplo de pedido: “Use pixel-art-por-codigo para desenhar um sprite original de 32×32 pixels, vista lateral, com matriz editável e PNG.”

## Exemplo local

Requer Python 3 e Pillow (`python3 -m pip install Pillow`). As ferramentas opcionais de malha 3D também usam NumPy (`python3 -m pip install numpy`).

```bash
python3 scripts/render.py assets/lantern/project.json --out output/lantern --preview-scale 8
```

Leia [SKILL.md](SKILL.md) para o fluxo completo. As técnicas e atribuições das fontes de estudo estão em [references/](references/). Imagens de tutoriais externos não estão incluídas.
