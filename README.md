# SahakarSeva · Cooperative Gig Services Platform

OOM (Object Oriented Modelling, 23CS5PCOOM) mini project · B.M.S. College of Engineering, Bengaluru · 2026–27
Smart India Hackathon 2026, problem statement **SIH26089**, *Cooperative Gig Services Platform for Household & Community Services* (Ministry of Cooperation).

**Team:** Dolly Singh (1BF24CS106) · Akshata (1BM25CS408) · Ambika (1BM25CS409) · Amrutha K A (1BM25CS410)
**Guide:** Dr. Swetha P C, Associate Professor, Department of CSE, BMSCE

Labour Cooperative Societies have skilled electricians, plumbers, caregivers and drivers, but no digital channel to reach households. SahakarSeva is a marketplace owned by the societies: every worker is a verified society member, the fare split is shown before booking (90% wage, 5% society fee, 2% welfare and insurance, material at actuals), and a society admin steps in when automatic matching fails.

## What is in this repository

| Folder | Contents |
| --- | --- |
| `diagrams/png/` | All UML diagrams as PNG and SVG: class, state, use case, sequence, activity, design patterns |
| `diagrams/src/` | Diagram sources: Graphviz `.dot` files (class, state) and Python scripts that draw the other four as SVG |
| `ui/` | Clickable prototype (plain HTML, CSS, JavaScript): customer app, worker app, cooperative console |
| `ui/screenshots/` | Screenshots used in the report |
| `model/` | Java domain model that follows the class diagram, with a demo of the booking scenario |
| `docs/` | Project report (PDF) and presentation |

## Run the prototype

Open `ui/index.html` in any browser; no server or install is needed. Use the bar at the top to move between the six screens:
home → book → track → pay & rate → worker app → cooperative console.

## Run the Java model

```bash
cd model
javac -d out $(find src -name "*.java")
java -cp out com.sahakarseva.model.Demo
```

The demo follows the sequence diagram: a customer books a plumber, the dispatcher finds a verified worker of the Basavanagudi society within 5 km, the worker starts the job with the customer's OTP, the invoice is paid, 2% goes to the worker's welfare account, and the booking is closed.

## Regenerate the diagrams

```bash
cd diagrams
dot -Tpng -Gdpi=120 src/class_diagram.dot -o png/class_diagram.png
dot -Tpng -Gdpi=120 src/state_diagram.dot -o png/state_diagram.png
for f in usecase sequence activity patterns; do
  PYTHONPATH=src python3 src/${f}_diagram.py && rsvg-convert -z 1.5 png/${f}_diagram.svg -o png/${f}_diagram.png
done
```

Needs Graphviz and `rsvg-convert` (librsvg).

## Models at a glance

- **Class diagram:** abstract `User` with `Customer`, `Worker` and `CooperativeAdmin`; `Booking` at the centre; aggregation (federation → society → worker), composition (worker → welfare account and skills, booking → invoice), derived attributes and constraints.
- **State diagram:** life of a `Booking`, with a nested `InService` state and concurrent `Settlement` regions for payment and feedback.
- **Use case, sequence, activity:** booking a service end to end, with include/extend, loop/alt fragments, swimlanes and fork/join.
- **Design patterns:** Publisher–Subscriber for notifications, Client–Dispatcher–Server for worker matching.

Names, societies and figures in the prototype are sample data.
