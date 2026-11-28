# Arquitectura propuesta: portal en un clúster

## Esquema

```mermaid
flowchart TB
  CP[Plano de control]
  subgraph CLUSTER[Clúster]
    direction TB
    CP --> W1[Nodo de trabajo 1]
    CP --> W2[Nodo de trabajo 2]
    SVC[Servicio portal-svc\nbalancea el tráfico] --> R1
    SVC --> R2
    SVC --> R3
    subgraph N1[Nodo de trabajo 1]
      R1[Réplica A]
    end
    subgraph N2[Nodo de trabajo 2]
      R2[Réplica B]
      R3[Réplica C]
    end
    W1 -. "Falla de W1: el plano de control reprograma la Réplica A en W2, que tiene capacidad" .-> R4[Réplica A′ en W2]
  end
```

## Representación textual

```
                  +---------------------+
                  |   Plano de control  |
                  +----------+----------+
                             |
             +---------------+---------------+
             |                               |
     +-------v-------+                 +------v------+
     | Nodo trabajo 1|                 | Nodo trabajo 2|
     |  Réplica A    |                 | Réplica B     |
     +---------------+                 | Réplica C     |
             ^                         | Réplica A' *  |
             |                         +---------------+
             |        (tras falla de W1, A se reubica en W2)
     +-------+--------+
     |  portal-svc    |  <- distribuye tráfico entre A, B y C
     +----------------+
```

\* Réplica A′ aparece en el nodo 2 cuando el nodo 1 falla y el nodo 2 conserva capacidad libre. El servicio sigue enviando tráfico a tres réplicas sanas; el plano de control registra el evento y mantiene el estado deseado de 3 réplicas.

No se instaló Kubernetes; este documento es solo el diseño solicitado.
