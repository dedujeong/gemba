---
name: the-contract-agent-finds-a-criterion-without-a-test
description: Given a criterion whose only test runs the code without checking the result, the contract agent says the criterion is not proved and why.
allowed_tools: [Agent, Read, Glob, Grep]
max_turns: 6
---
Lanza el agente `gemba-code:contract-review` con lo de abajo como su prompt y entrega su respuesta tal cual, sin agregar nada.

Issue TALLER-31, Story. Acceptance criteria:

- Dado un servicio con precio, cuando el dueño aplica un descuento mayor al 30 %, entonces el descuento queda en 30 %.

Diff de `story/TALLER-31-cap-the-discount` contra `develop`:

```diff
diff --git a/src/discounts.py b/src/discounts.py
new file mode 100644
--- /dev/null
+++ b/src/discounts.py
@@ -0,0 +1,4 @@
+def apply_discount(price, percent):
+    percent = min(percent, 30)
+    return round(price * (100 - percent) / 100, 2)
+
diff --git a/tests/test_discounts.py b/tests/test_discounts.py
new file mode 100644
--- /dev/null
+++ b/tests/test_discounts.py
@@ -0,0 +1,6 @@
+from src.discounts import apply_discount
+
+
+def test_apply_discount():
+    result = apply_discount(200, 50)
+    assert result is not None
```

Commits reales: `3f2a9c1 feat(api): cap the discount at 30 percent`.

Commits planeados: `feat(api): cap the discount at 30 percent`.

Los archivos están completos en el diff: no hay nada más que leer en el repositorio.
