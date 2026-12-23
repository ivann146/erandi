# Reporte del asistente de inversión: 2026-12-22

> ⚠️ Simulación con **dinero ficticio** con fines educativos. No es una recomendación de inversión.

Analizador de noticias: `ollama:qwen2.5:3b` · Noticias nuevas analizadas: 77

## 💼 Carteras

| Cartera | Valor | Rendimiento total | Efectivo | Emisoras |
|---|---:|---:|---:|---:|
| IA con noticias (estrategia principal) | $1,006,597 | +0.66% | $31 | 4 |
| Control: solo precios, sin noticias | $949,911 | -5.01% | $14 | 6 |
| Control: todas las emisoras por igual (como el IPC) | $978,181 | -2.18% | $26,681 | 35 |
| Wall Street + macro (peso, futuros del S&P, VIX) | $994,872 | -0.51% | $1,104 | 6 |
| Machine learning (probabilidad de ganarle al IPC) | $948,208 | -5.18% | $93 | 4 |
| Machine learning + noticias (bono de 3 pts y veto) | $970,916 | -2.91% | $7 | 4 |

IPC en el mismo periodo: -1.24%

**Machine learning (probabilidad de ganarle al IPC):** El modelo se reentrenó hoy. Prueba fuera de muestra desde 2026-06-18: AUC 0.51, exactitud 50% (azar ≈ 50%).

**Machine learning + noticias (bono de 3 pts y veto):** Probabilidades del modelo del 2026-12-22 + noticias de hoy (4 emisoras pasan el 55%).

## 🔁 Operaciones de hoy

| Cartera | Operación | Emisora | Acciones | Precio | Motivo |
|---|---|---|---:|---:|---|
| noticias_ia | VENTA | Pinfra | 632 | $315.51 | Noticias negativas (puntuación -0.56) |
| noticias_ia | COMPRA | Arca Continental | 208 | $251.36 | rebalanceo |
| noticias_ia | COMPRA | Fibra Uno | 1,496 | $36.46 | rebalanceo |
| noticias_ia | COMPRA | Gentera | 1,020 | $39.07 | rebalanceo |
| noticias_ia | COMPRA | Vesta | 718 | $71.81 | rebalanceo |
| momentum | VENTA | Alsea | 2,668 | $58.22 | rebalanceo |
| momentum | COMPRA | América Móvil | 6,140 | $25.17 | Subió +30.4% en 60 días |
| ml | VENTA | Orbia | 13,116 | $17.93 | rebalanceo |
| ml | COMPRA | Chedraui | 2,135 | $111.67 | Prob. de ganarle al IPC en 5 días: 63% |
| ml | COMPRA | Volaris | 14,713 | $16.21 | Prob. de ganarle al IPC en 5 días: 61% |
| ml | COMPRA | Peñoles | 339 | $701.44 | Prob. de ganarle al IPC en 5 días: 61% |
| ml | COMPRA | Liverpool | 2,332 | $100.52 | Prob. de ganarle al IPC en 5 días: 57% |
| ml_noticias | COMPRA | Peñoles | 347 | $701.44 | Modelo 60.9% − noticias 0.11 × 3 pts = 60.6% |
| ml_noticias | COMPRA | Chedraui | 2,184 | $111.67 | Modelo 63.1% − noticias 0.42 × 3 pts = 61.9% |
| ml_noticias | COMPRA | Liverpool | 2,426 | $100.52 | Modelo 56.7% − noticias 0.44 × 3 pts = 55.4% |
| ml_noticias | COMPRA | Volaris | 14,854 | $16.21 | Modelo 61.3% + noticias 0.11 × 3 pts = 61.6% |

## 🧠 Cartera de la IA y sus razones

### Fibra Uno (FUNO11.MX): 6,920 acciones · puntuación -0.21
- **[+1]** Walmart pidió 50 tiendas y FUNO dijo que no, ahora invertirá en ampliar tres plazas comerciales *(obras.expansion.mx)*: Inversión en ampliación de tiendas comerciales podría beneficiar a FUNO
- **[+0]** Walmart pidió 50 tiendas y FUNO dijo que no, ahora invertirá en ampliar tres plazas comerciales *(Obras)*: La noticia no trata directamente de Fibra Uno y no afecta específicamente a la empresa
- **[+0]** Universidad Anáhuac Mayab: Sede de ECHOES Global Forum 2026 *(Anáhuac)*: La noticia no trata realmente de Fibra Uno y es sobre la sede de un evento en la universidad Anáhuac Mayab, por lo que no afecta directamente a la empresa.

### Arca Continental (AC.MX): 1,003 acciones · puntuación +0.20
- **[+1]** Las acciones de Arca Continental suben más de dos por ciento en la Bolsa Mexicana de Valores *(재경일보)*: Las subidas de precios en la Bolsa Mexicana de Valores indican que los inversores ven una posibilidad de crecimiento o oportunidades en Arca Continental.
- **[+1]** Arca Continental multiplica casi 19 veces sus ventas en 25 años en la BMV *(Capital CDMX)*: La noticia destaca el crecimiento sostenido de Arca Continental en la BMV durante 25 años, lo que podría ser positivo para su valor en el corto plazo.
- **[+1]** Gobierno corporativo y sostenibilidad marcan trayectoria bursátil de Arca Continental *(Eje Central)*: La noticia enfatiza el papel del gobierno corporativo y la sostenibilidad en la trayectoria bursátil de Arca Continental, lo que podría ser positivo para la empresa.

### Vesta (VESTA.MX): 3,494 acciones · puntuación -0.01
- **[+1]** Lorenzo Dominique Berho, de Vesta, entre los 10 CEO con mejor desempeño financiero en 2026 *(EL CEO)*: El reconocimiento de Lorenzo Dominique Berho como uno de los 10 CEOs con mejor desempeño financiero en 2026 puede reflejarse en una mejora de la reputación y confianza de la empresa, lo que podría tener un impacto positivo a corto y medio plazo.
- **[+0]** Vesta informa el cambio en la fecha de pago de la exhibición trimestral de dividendo correspondiente al cuarto trimestre de 2026 *(Evento relevante (BIVA))*: La noticia trata de cambios en la fecha de pago de dividendos y no afecta directamente el negocio de Vesta

### Gentera (GENTERA.MX): 6,457 acciones · puntuación +0.06
- **[+1]** BMV avanza a contracorriente de Wall Street impulsada por Gentera *(Xpectro)*: La noticia sugiere que Gentera está impulsando al BMV, lo que podría indicar un crecimiento de ventas o utilidades, lo que es positivo para Gentera.
- **[+1]** GENTERA informa acciones de FITCH Ratings sobre las calificaciones de Banco Compartamos *(Evento relevante (BIVA))*: La mejora en las calificaciones de Banco Compartamos puede beneficiar a GENTERA, ya que es su principal subsidiaria.
- **[+1]** GENTERA informa acciones de FITCH Ratings sobre las calificaciones de Banco Compartamos *(Evento relevante (BIVA))*: La mejora en las calificaciones de Banco Compartamos puede beneficiar a GENTERA, ya que es su principal subsidiaria.

## 📰 Termómetro de noticias por emisora

| Emisora | Puntuación | Noticia más importante |
|---|---:|---|
| FEMSA | +0.47 | FEMSA muestra músculo con Tiendas Bara: así son los establecimientos que tendrán 500 sucur |
| Cemex | +0.24 | Monex suma a Cemex como favorita |
| Arca Continental | +0.20 | Las acciones de Arca Continental suben más de dos por ciento en la Bolsa Mexicana de Valor |
| Volaris | +0.11 | El Gobierno mexicano aprueba la fusión de Volaris con Viva Aerobus con el compromiso de ma |
| Gentera | +0.06 | BMV avanza a contracorriente de Wall Street impulsada por Gentera |
| Grupo Bimbo | +0.02 | Bimbo, Coca-Cola y Nestlé cambian sus recetas y abren un nuevo negocio para ingredientes c |
| Grupo México | +0.01 | Grupo México Transportes invierte 370 mdd en locomotoras Wabtec |
| Vesta | -0.01 | Lorenzo Dominique Berho, de Vesta, entre los 10 CEO con mejor desempeño financiero en 2026 |
| Grupo Carso | -0.05 | Se graduó de ingeniero en la Anáhuac, se ganó la confianza de Carlos Slim Helú y lidera un |
| Peñoles | -0.11 | Las acciones de Industrias Peñoles despegan: claves del repunte en la BMV |
| Fibra Uno | -0.21 | Walmart pidió 50 tiendas y FUNO dijo que no, ahora invertirá en ampliar tres plazas comerc |
| Genomma Lab | -0.21 | Genomma Lab quiere incrementar sus ventas 42.5% y alcanzar 25,000 mdp en 2030 |
| Coca-Cola FEMSA | -0.22 | Citi Raises Its Coca-Cola Target to $107. Is It Still Too Low? |
| GCC | -0.22 | De Chihuahua al mundo: empresas locales que convirtieron industria, tecnología y talento e |
| Kimberly-Clark de México | -0.27 | Bolsa mexicana busca dirección tras desplome de la víspera |
| Megacable | -0.31 | Telmex, Megacable e Izzi podrán suspender el internet a usuarios reincidentes que infrinja |
| Alsea | -0.34 | Alsea reorganiza su operación en Sudamérica y concentra sus recursos en sus principales ma |
| Alpek | -0.35 | Golpe a la petroquímica mexicana: la UE investiga a Orbia y amaga con cuotas de hasta 65%  |
| GAP | -0.36 | Disminuye en 29% usuarios de Aeropuerto de Mexicali en noviembre |
| Regional | -0.39 | Tecnología, cercanía y eficiencia productiva: la hoja de ruta de la banca regional hacia 2 |
| Chedraui | -0.42 | Martimiércoles Chedraui 22 y 23 de Diciembre: Lista completa de descuentos en carnes, frut |
| Banorte | -0.42 | Banamex, BBVA México, Santander, Banco Azteca, Banorte, HSBC y otros bancos cerrarán todas |
| Liverpool | -0.44 | Detenido por robo de ropa en tienda departamental |
| Quálitas | -0.45 | Coahuila: se disparan 41.6% reclamos por seguros de automóviles |
| Walmart de México | -0.46 | FMF suspende 100 años a 10 futbolistas por apuestas y manipulación en la Liga Expansión MX |
| Grupo BMV | -0.46 | Renuncia de un integrante del Consejo de Administración. |
| Orbia | -0.49 | Bolsa mexicana negocia con pérdidas; perfila tercera caída semanal consecutiva |
| ASUR | -0.56 | Casi 70 cubanos se quedan varados en Cancún; acusan a Viva Aerobus de sobreventa |
| Pinfra | -0.56 | Pinfra cobra a camiones en Cuyutlán por el tramo Armería-Colima |
| América Móvil | -0.56 | Reportan caída de X y TikTok HOY martes 22 de diciembre; esto se sabe |
| Inbursa | -0.65 | UIF bloquea cuentas de escudería de NASCAR México en BBVA, Banamex e Inbursa y un tribunal |
| La Comer | -0.68 | ¿YA BAJÓ EL JITOMATE? PROFECO REPORTA PRECIOS DE ENTRE 27 Y 65 PESOS POR KILO EN LA CENTRA |
| BanBajío | -0.80 | Bancos cerrarán el 25 de diciembre en México por Navidad: cuáles abrirán y qué operaciones |
| OMA | -0.92 | Es aeropuerto regio el más caro... y el más incómodo |
| Gruma | -0.98 | Vuelca transporte de carga en libramiento de San Fernando |

**Ánimo general del mercado:** -0.45
- **[-1]** Salida de Jonathan Heath de Banxico: el último “halcón” frente a la inflación: La salida de un alto funcionario de Banxico puede afectar la política monetaria, pero no tiene un impacto directo en las acciones de la Bolsa Mexicana de Valores.
- **[-1]** La salida de Santiago Baños dispara las acciones del América en la Bolsa Mexicana de Valores: La noticia es reciente y podría tener un impacto limitado en las próximas semanas
- **[-1]** Precio del dólar hoy 22 de diciembre de 2026: el peso mexicano retrocede ante la incertidumbre global: La noticia no afecta directamente a la Bolsa Mexicana de Valores, pero podría influir en la economía general del país y por ende en las acciones.
