## Patrón de diseño COMMAND

Hoy vamos a hablar del patrón **Command**.

Imagina que eres el dueño de un restaurante muy ocupado. Tienes un **Chef** experto en la cocina, pero él no puede estar atendiendo a todos los clientes, tomando pedidos y cocinando al mismo tiempo. Además, si un cliente cambia de opinión y quiere cambiar su orden, ¿cómo se lo comunica al Chef sin causar un caos?

Aquí es donde entra el **Patrón de Diseño Command (Comando)**.

### ¿Qué es el Patrón Command?

El patrón Command convierte una **solicitud** (como un pedido de comida) en un **objeto**. Al hacer esto, el pedido deja de ser solo una instrucción hablada que se pierde en el aire y se convierte en algo tangible que puedes guardar, pasar de mano en mano o incluso cancelar.

### La Analogía del Restaurante

Para entenderlo, desglosemos a los personajes:
1. **El Cliente (El que inicia la acción):** Es quien tiene la necesidad (hambre). Él no sabe cómo cocinar, solo sabe qué quiere.    
2. **El Mesero (El que crea el Comando):** Él toma la orden del cliente y la escribe en una **comanda** (el "objeto comando"). El mesero no cocina, solo entrega la comanda al Chef.    
3. **La Comanda (El Comando):** Es el papelito donde está escrito: _"Preparar hamburguesa con queso sin cebolla"_. Este papel contiene toda la información necesaria para que la tarea se realice.    
4. **El Chef (El Receptor):** Es quien finalmente recibe la comanda y ejecuta la acción (cocinar).    

#### ¿Por qué esto es brillante?

- **Puedes poner pedidos en espera:** Si el Chef está muy ocupado, las comandas se acumulan en una fila. Él las va sacando una por una.    
- **Puedes deshacer o cambiar:** Si el cliente dice "¡espera, quería papas fritas en lugar de ensalada!", el mesero solo tiene que tomar la comanda original, tachar algo o pedir una nueva, sin que el Chef se vuelva loco tratando de adivinar qué pasó.    
- **El Chef y el Cliente no se conocen:** El Chef no necesita saber quién pidió la comida, solo necesita saber qué dice la comanda. Esto hace que el código sea muy limpio y ordenado.    

### ¿Cómo se ve esto en el mundo del Software?

En programación, cada vez que haces clic en un botón de "Guardar", "Deshacer" o "Imprimir", estás usando el patrón Command.

- El **Botón** es el que invoca la acción.    
- La **Clase Comando** (el objeto) encapsula la lógica de lo que se debe hacer.    
- El **Sistema** (el receptor) ejecuta la lógica cuando recibe el objeto.    

### Resumen para recordar

- **Encapsular:** Convierte una acción en un objeto.    
- **Desacoplar:** El que pide (Cliente) no necesita saber cómo se hace el trabajo (Receptor).    
- **Flexibilidad:** Puedes guardar comandos en una lista, ejecutarlos después, deshacerlos (Undo) o ponerlos en cola.

### ¿Por qué este código es "pro"?

1. **El `Mesero` no sabe cocinar:** Nota que el `Mesero` no tiene idea de qué hace `cocinar_hamburguesa()`. Él solo sabe que cualquier objeto que reciba tiene un método `.ejecutar()`.    
2. **Facilidad para escalar:** Si mañana quieres añadir un `ComandoPizza`, solo creas la clase sin tocar ni una línea del código del `Mesero` o del `Chef` (esto sigue un principio de diseño llamado _Abierto/Cerrado_).    
3. **Cola de espera:** Si te fijas, guardamos los comandos en una lista (`cola_de_pedidos`). Esto permite que el sistema procese tareas a su propio ritmo.