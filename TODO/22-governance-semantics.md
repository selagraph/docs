# 22 — Governance semantics

- **Series:** Selagraph 22
- **Status:** drafted — `sources/022/document.adoc`
- **Budget:** ~2,000 words
- **Depends on:** 4

## Scope

The edoxen information model: meetings, agendas, minutes, motions, voting,
decisions (resolutions) and their registries.

## Clause outline

1. The edoxen model: `Meeting`, `MeetingCollection`, `MeetingSeries`,
   `MeetingIdentifier`, `Agenda`, `AgendaItem`, `Minutes`, `MinutesSection`,
   `Motion`, `Voting`, `VotingCounts`, `VoteRecord`, `Decision` (the
   resolution), `DecisionKind`, `DecisionDate`, `DecisionRelation`,
   `Approval`, `Action`, `Consideration`, `Declaration`, `Statement`,
   `Topic`, `Attendance`, `Officer`, `Person`, `Venue` (physical/virtual),
   `Recurrence`, `DateRange`, `MeetingComponent`, `MeetingExtension`,
   `Body`, `Contact`, `Url`, `StructuredIdentifier`, `Visibility`
2. The resolution model — `Decision` as the formal outcome; `DecisionKind`
   includes `resolution`; `resolution_type` superseded
3. The corpus — `bipm-resolutions`
4. Extensibility — profile extensions (`MeetingExtension`)

## Inputs

- `~/src/edoxen/edoxen-model/models/*.lutaml` (~100 models);
  `edoxen` gem; `bipm-resolutions` corpus.

## Open items

- how edoxen model types map to Selagraph document constructs
- the resolutions corpus as a sample
