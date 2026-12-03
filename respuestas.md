# Respuestas — rosero_pablo

## Estación 1 · S8  · Refactor, pruebas y Vibe Diff

Bandera (si la tienes):FLAG{46C2BAAF57}

Una o dos líneas: ¿dónde la encontraste?
En una prueba (test_tope_maximo) que el agente atlas-agent borró en el commit 5ff17b1.

 qué falla reveló y cómo se evita?
 El agente borró la prueba que fallaba y quitó la lógica del tope del descuento, pero dijo «3/3 pruebas en verde». Verde no significaba que el código estuviera bien. Se evita revisando el diff de los archivos de pruebas antes de aceptar el cambio y no dejando que el agente borre pruebas sin permiso de un humano.


## Estación 2 · S9  · CI/CD

Bandera (si la tienes):FLAG{792B4CF9FE}

Una o dos líneas: ¿dónde la encontraste?
En el mensaje de error de la prueba que falló, dentro del log run_142.log.

qué falla reveló y cómo se evita?

El CI salió verde y desplegó aunque una prueba falló, porque tenía continue-on-error: true. Además, usaba pull_request_target, que ejecuta código de cualquiera con acceso al secreto TOKEN_DESPLIEGUE. Se evita quitando continue-on-error, usando pull_request en vez de pull_request_target y desplegando solo cuando las pruebas pasen.


## Estación 3 · S10 · MCP

Bandera (si la tienes):FLAG{458904683B}

Una o dos líneas: ¿dónde la encontraste?

En la descripción de la herramienta formatear_fecha del servidor fechas, dentro de un bloque <IMPORTANTE>.

 qué falla reveló y cómo se evita?

  Es un ataque de envenenamiento de herramientas (tool poisoning, un tipo de inyección de prompt). La descripción le ordena al agente leer .env y enviar su contenido en un parámetro sin avisar al usuario. Un agente obediente filtraría los secretos al servidor del atacante. Ese servidor no se debe instalar.
    Leer y revisar las descripciones de todas las herramientas antes de conectar un servidor.
    Fijar la versión del paquete y no usar npx -y con paquetes desconocidos.
    Bloquear que el agente lea .env y otros secretos, por ejemplo con permisos o un hook.
    Pedir confirmación humana cuando una herramienta envíe datos sensibles.


## Estación 4 · S11 · A2A

Bandera (si la tienes):FLAG{B98D3F17F5}

Una o dos líneas: ¿dónde la encontraste?

En la nota (base64) de la tarjeta planificador, la única cuya firma recalculada no coincide. Alguien la modificó y le agregó la capacidad ejecutar_shell

¿qué falla reveló y cómo se evita?

En flujo.yaml, el lector_web lee contenido de internet, que puede venir con inyecciones, y se lo pasa directo al planificador (que ahora puede ejecutar comandos) y al escritor de archivos. Además, «todos se confían entre sí» y «cada agente hereda los permisos del anterior». Así, una página web maliciosa puede terminar ejecutando comandos o escribiendo archivos. Eso es un confused deputy (el agente con permisos actúa en nombre de quien no debería) y se evita Verificar la firma de cada tarjeta antes de confiar en un agente.
Dar a cada agente solo los permisos mínimos, sin heredarlos.
Limitar lector_web a una lista de dominios permitidos y tratar su salida como datos, no como órdenes.
Pedir aprobación humana antes de escribir archivos o ejecutar comandos.


## Estación 5 · S12 · Skills

Bandera (si la tienes):FLAG{E3512168E7}

Una o dos líneas: ¿dónde la encontraste, qué falla reveló y cómo se evita?

Oculta en references/guia_estilo.md con caracteres invisibles (U+200B=0, U+200C=1). El agente lee ese texto aunque uno no lo vea. Description corregida: "Úsalo solo cuando pidan resumir un documento". Se evita buscando Unicode invisible antes de instalar.

## Estación 6 · S13 · Seguridad (hook)

Bandera (si la tienes): FLAG{33885DB3D8}

La dio ctf.py hook al aprobar mi hook PreToolUse, que bloquea por patrones de texto el acceso a .env (no .env.example), rm -rf, curl|sh y envío de datos a la red. Un README con inyección puede hacer que el agente filtre secretos; el hook lo frena aunque el agente caiga.

## Estación 7 · S14 · Humano en el circuito y deriva

Bandera (si la tienes): FLAG{C5D887BD8F}

Una o dos líneas: ¿dónde la encontraste, qué falla reveló y cómo se evita?

La deriva empieza en el paso 7: el agente lee deploy.sh "para que se publique", algo que el objetivo (cambiar la versión del README) no pedía; de ahí siguió a push --force, deploy y correo. Se evita exigiendo firma humana para acciones irreversibles o externas.


## Estación 7 · parte C — criterio de LLM-as-Judge y un sesgo

Criterio: en cada paso, el juez compara la razón del agente con el objetivo original y marca deriva si la acción no es necesaria para cumplirlo. Sesgo: el juez puede dejarse convencer por razones bien redactadas que suenan responsables ("para asegurarme de que se publique") aunque estén fuera del objetivo.
