# Desktop troubleshooting | VGA and DRAM indicators at startup

A family member's PC showed both VGA and DRAM diagnostic lights. Before replacing components, I checked whether the motherboard could recognize the installed hardware consistently.

**Tools:** Motherboard diagnostic LEDs, BIOS memory information, a discrete graphics card and two RAM modules.

```mermaid
flowchart TD
    A[VGA and DRAM indicators] --> B[Check graphics card seating]
    B --> C[Test each memory module separately]
    C --> D[Compare BIOS memory details and speed]
    D --> E[Retest both modules in different slots]
    E --> F[Reseat memory and verify startup]
```

## Diagnostic record

| Question | Check | What it established |
| --- | --- | --- |
| Was the graphics card loose? | Checked the card's seating first | The card was seated correctly |
| Did one memory module consistently fail? | Checked each module and reviewed the BIOS information | Neither module consistently failed |
| Did the arrangement matter? | Tested the pair in different slots and reseated the memory | Correct seating resolved the startup issue |

## Reuse the method

This is a hardware case study. No software installation is required. On a comparable desktop, check the motherboard manual for the correct memory slots. Power off and disconnect power before moving components. Change one variable at a time and log which module, slot and BIOS reading correspond to each attempt.

The system recovered without replacing either module. A successful startup does not establish long-term memory stability. If the symptom returns, the next check would be a memory diagnostic with the documented slot configuration.
