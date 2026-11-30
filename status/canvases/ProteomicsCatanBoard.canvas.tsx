import {
  Card,
  CardBody,
  CardHeader,
  Divider,
  Grid,
  H1,
  H2,
  H3,
  Pill,
  Row,
  Select,
  Stack,
  Stat,
  Table,
  Text,
  Toggle,
  useHostTheme,
  useMemo,
  useState,
  type CSSProperties,
} from "cursor/canvas";

type Node = {
  id: string;
  name: string;
  region: string;
  status: string;
  listed: number;
  annotated: number;
  in_corpus: number;
  covered: number;
  todo: number;
  blocked: number;
  sandbox: number;
};
type Link = { a: string; b: string; shared: number };
const DATA: { nodes: Node[]; links: Link[] } = {"nodes": [{"id": "sweden", "name": "Sweden", "region": "nordic", "status": "in_progress", "listed": 597, "annotated": 297, "in_corpus": 126, "covered": 423, "todo": 0, "blocked": 171, "sandbox": 3}, {"id": "denmark", "name": "Denmark", "region": "nordic", "status": "in_progress", "listed": 959, "annotated": 495, "in_corpus": 352, "covered": 847, "todo": 0, "blocked": 103, "sandbox": 9}, {"id": "norway", "name": "Norway", "region": "nordic", "status": "in_progress", "listed": 348, "annotated": 229, "in_corpus": 83, "covered": 312, "todo": 0, "blocked": 32, "sandbox": 4}, {"id": "finland", "name": "Finland", "region": "nordic", "status": "in_progress", "listed": 194, "annotated": 102, "in_corpus": 66, "covered": 168, "todo": 0, "blocked": 26, "sandbox": 0}, {"id": "iceland", "name": "Iceland", "region": "nordic", "status": "in_progress", "listed": 6, "annotated": 4, "in_corpus": 0, "covered": 4, "todo": 0, "blocked": 2, "sandbox": 0}, {"id": "singapore", "name": "Singapore", "region": "sea", "status": "in_progress", "listed": 263, "annotated": 33, "in_corpus": 103, "covered": 136, "todo": 100, "blocked": 24, "sandbox": 3}, {"id": "thailand", "name": "Thailand", "region": "sea", "status": "in_progress", "listed": 94, "annotated": 36, "in_corpus": 33, "covered": 69, "todo": 0, "blocked": 14, "sandbox": 11}, {"id": "malaysia", "name": "Malaysia", "region": "sea", "status": "in_progress", "listed": 44, "annotated": 9, "in_corpus": 18, "covered": 27, "todo": 0, "blocked": 9, "sandbox": 8}, {"id": "vietnam", "name": "Vietnam", "region": "sea", "status": "in_progress", "listed": 5, "annotated": 1, "in_corpus": 2, "covered": 3, "todo": 0, "blocked": 2, "sandbox": 0}, {"id": "philippines", "name": "Philippines", "region": "sea", "status": "in_progress", "listed": 3, "annotated": 3, "in_corpus": 0, "covered": 3, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "indonesia", "name": "Indonesia", "region": "sea", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "myanmar", "name": "Myanmar", "region": "sea", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "laos", "name": "Laos", "region": "sea", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "cambodia", "name": "Cambodia", "region": "sea", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "brunei", "name": "Brunei", "region": "sea", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "timor_leste", "name": "Timor-Leste", "region": "sea", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "india", "name": "India", "region": "south_asia", "status": "in_progress", "listed": 384, "annotated": 1, "in_corpus": 195, "covered": 196, "todo": 188, "blocked": 0, "sandbox": 0}, {"id": "pakistan", "name": "Pakistan", "region": "south_asia", "status": "in_progress", "listed": 13, "annotated": 1, "in_corpus": 11, "covered": 12, "todo": 0, "blocked": 1, "sandbox": 0}, {"id": "nepal", "name": "Nepal", "region": "south_asia", "status": "in_progress", "listed": 1, "annotated": 1, "in_corpus": 0, "covered": 1, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "sri_lanka", "name": "Sri Lanka", "region": "south_asia", "status": "in_progress", "listed": 7, "annotated": 3, "in_corpus": 4, "covered": 7, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "bangladesh", "name": "Bangladesh", "region": "south_asia", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "bhutan", "name": "Bhutan", "region": "south_asia", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "maldives", "name": "Maldives", "region": "south_asia", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "afghanistan", "name": "Afghanistan", "region": "south_asia", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "israel", "name": "Israel", "region": "middle_east", "status": "in_progress", "listed": 443, "annotated": 2, "in_corpus": 240, "covered": 242, "todo": 201, "blocked": 0, "sandbox": 0}, {"id": "turkey", "name": "Turkey", "region": "middle_east", "status": "scoped", "listed": 53, "annotated": 0, "in_corpus": 23, "covered": 23, "todo": 30, "blocked": 0, "sandbox": 0}, {"id": "saudi_arabia", "name": "Saudi Arabia", "region": "middle_east", "status": "scoped", "listed": 54, "annotated": 0, "in_corpus": 17, "covered": 17, "todo": 37, "blocked": 0, "sandbox": 0}, {"id": "egypt", "name": "Egypt", "region": "middle_east", "status": "scoped", "listed": 33, "annotated": 0, "in_corpus": 20, "covered": 20, "todo": 13, "blocked": 0, "sandbox": 0}, {"id": "iran", "name": "Iran", "region": "middle_east", "status": "in_progress", "listed": 15, "annotated": 0, "in_corpus": 6, "covered": 6, "todo": 8, "blocked": 1, "sandbox": 0}, {"id": "uae", "name": "United Arab Emirates", "region": "middle_east", "status": "in_progress", "listed": 32, "annotated": 1, "in_corpus": 11, "covered": 12, "todo": 20, "blocked": 0, "sandbox": 0}, {"id": "qatar", "name": "Qatar", "region": "middle_east", "status": "in_progress", "listed": 17, "annotated": 5, "in_corpus": 9, "covered": 14, "todo": 0, "blocked": 2, "sandbox": 1}, {"id": "lebanon", "name": "Lebanon", "region": "middle_east", "status": "in_progress", "listed": 2, "annotated": 1, "in_corpus": 1, "covered": 2, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "cyprus", "name": "Cyprus", "region": "middle_east", "status": "in_progress", "listed": 4, "annotated": 1, "in_corpus": 2, "covered": 3, "todo": 0, "blocked": 1, "sandbox": 0}, {"id": "kuwait", "name": "Kuwait", "region": "middle_east", "status": "scoped", "listed": 6, "annotated": 0, "in_corpus": 6, "covered": 6, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "jordan", "name": "Jordan", "region": "middle_east", "status": "in_progress", "listed": 1, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 1, "sandbox": 0}, {"id": "syria", "name": "Syria", "region": "middle_east", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "iraq", "name": "Iraq", "region": "middle_east", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "oman", "name": "Oman", "region": "middle_east", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "yemen", "name": "Yemen", "region": "middle_east", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "bahrain", "name": "Bahrain", "region": "middle_east", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "palestine", "name": "Palestine", "region": "middle_east", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "kazakhstan", "name": "Kazakhstan", "region": "central_asia", "status": "scoped", "listed": 2, "annotated": 0, "in_corpus": 2, "covered": 2, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "uzbekistan", "name": "Uzbekistan", "region": "central_asia", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "kyrgyzstan", "name": "Kyrgyzstan", "region": "central_asia", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "tajikistan", "name": "Tajikistan", "region": "central_asia", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "turkmenistan", "name": "Turkmenistan", "region": "central_asia", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "australia", "name": "Australia", "region": "oceania", "status": "in_progress", "listed": 1209, "annotated": 6, "in_corpus": 495, "covered": 501, "todo": 700, "blocked": 2, "sandbox": 6}, {"id": "new_zealand", "name": "New Zealand", "region": "oceania", "status": "scoped", "listed": 97, "annotated": 0, "in_corpus": 38, "covered": 38, "todo": 57, "blocked": 0, "sandbox": 2}, {"id": "papua_new_guinea", "name": "Papua New Guinea", "region": "oceania", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "fiji", "name": "Fiji", "region": "oceania", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "samoa", "name": "Samoa", "region": "oceania", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "tonga", "name": "Tonga", "region": "oceania", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "vanuatu", "name": "Vanuatu", "region": "oceania", "status": "not_started", "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}], "links": [{"a": "denmark", "b": "sweden", "shared": 643}, {"a": "denmark", "b": "norway", "shared": 201}, {"a": "finland", "b": "norway", "shared": 109}, {"a": "finland", "b": "sweden", "shared": 77}, {"a": "norway", "b": "sweden", "shared": 70}, {"a": "denmark", "b": "finland", "shared": 42}]};

const REGIONS = [
  { id: "nordic", label: "Nordic" },
  { id: "middle_east", label: "Middle East" },
  { id: "south_asia", label: "South Asia" },
  { id: "sea", label: "Southeast Asia" },
  { id: "central_asia", label: "Central Asia" },
  { id: "oceania", label: "Oceania" },
] as const;

type Metric = "covered" | "listed" | "density";

/** Pointy-top axial → pixel */
function axialToPixel(q: number, r: number, size: number) {
  return {
    x: size * (1.5 * q),
    y: size * (Math.sqrt(3) / 2 * q + Math.sqrt(3) * r),
  };
}

function hexPoints(cx: number, cy: number, size: number): string {
  const pts: string[] = [];
  for (let i = 0; i < 6; i++) {
    const a = (Math.PI / 180) * (60 * i - 30);
    pts.push(`${cx + size * Math.cos(a)},${cy + size * Math.sin(a)}`);
  }
  return pts.join(" ");
}

/** Catan road along the shared edge between two hex centers */
function roadEndpoints(
  ax: number,
  ay: number,
  bx: number,
  by: number,
  size: number
) {
  const mx = (ax + bx) / 2;
  const my = (ay + by) / 2;
  const dx = bx - ax;
  const dy = by - ay;
  const len = Math.hypot(dx, dy) || 1;
  // edge direction is perpendicular to center–center
  const px = -dy / len;
  const py = dx / len;
  const half = size * 0.48;
  return {
    x1: mx - px * half,
    y1: my - py * half,
    x2: mx + px * half,
    y2: my + py * half,
  };
}

function densityOf(n: Node): number {
  return n.listed > 0 ? n.covered / n.listed : 0;
}

function metricValue(n: Node, m: Metric): number {
  if (m === "covered") return n.covered;
  if (m === "listed") return n.listed;
  return densityOf(n);
}

/** Spiral axial cells: ring 0, then ring 1, … */
function spiralCells(n: number): { q: number; r: number }[] {
  const out: { q: number; r: number }[] = [{ q: 0, r: 0 }];
  if (n <= 1) return out.slice(0, n);
  let ring = 1;
  while (out.length < n) {
    let q = -ring;
    let r = 0;
    const dirs = [
      [1, -1],
      [1, 0],
      [0, 1],
      [-1, 1],
      [-1, 0],
      [0, -1],
    ];
    for (const [dq, dr] of dirs) {
      for (let i = 0; i < ring; i++) {
        out.push({ q, r });
        q += dq;
        r += dr;
        if (out.length >= n) return out;
      }
    }
    ring++;
  }
  return out;
}

/** Fixed Nordic layout so co-auth pairs sit on neighboring hexes */
const NORDIC_AXIAL: Record<string, { q: number; r: number }> = {
  denmark: { q: 0, r: 0 },
  sweden: { q: 1, r: 0 },
  norway: { q: 0, r: -1 },
  finland: { q: 1, r: -1 },
  iceland: { q: -1, r: 0 },
};

/** Island anchors on the board (pixel offsets) */
const ISLAND_ORIGIN: Record<string, { x: number; y: number }> = {
  nordic: { x: 280, y: 210 },
  middle_east: { x: 520, y: 200 },
  south_asia: { x: 720, y: 280 },
  sea: { x: 700, y: 450 },
  oceania: { x: 480, y: 480 },
  central_asia: { x: 500, y: 80 },
};

export default function ProteomicsCatanBoard() {
  const theme = useHostTheme();
  const [metric, setMetric] = useState<Metric>("covered");
  const [selected, setSelected] = useState<string | null>(null);
  const [showEmpty, setShowEmpty] = useState(false);
  const [selectedRoad, setSelectedRoad] = useState<string | null>(null);

  const HEX = 34;
  const W = 920;
  const H = 600;

  const regionColor = useMemo(() => {
    const seq = theme.chart.sequence;
    const map: Record<string, string> = {};
    REGIONS.forEach((r, i) => {
      map[r.id] = seq[i % seq.length];
    });
    return map;
  }, [theme]);

  const byId = useMemo(() => {
    const m = new Map<string, Node>();
    for (const n of DATA.nodes) m.set(n.id, n);
    return m;
  }, []);

  const visible = useMemo(() => {
    return DATA.nodes.filter((n) => showEmpty || n.listed > 0 || n.covered > 0);
  }, [showEmpty]);

  const layout = useMemo(() => {
    const pos = new Map<string, { x: number; y: number; q: number; r: number }>();
    for (const region of REGIONS) {
      const origin = ISLAND_ORIGIN[region.id];
      const members = visible
        .filter((n) => n.region === region.id)
        .sort((a, b) => b.covered - a.covered || b.listed - a.listed);
      if (!members.length) continue;

      if (region.id === "nordic") {
        for (const n of members) {
          const ar = NORDIC_AXIAL[n.id] ?? { q: 0, r: 0 };
          const p = axialToPixel(ar.q, ar.r, HEX);
          pos.set(n.id, { x: origin.x + p.x, y: origin.y + p.y, q: ar.q, r: ar.r });
        }
      } else {
        const cells = spiralCells(members.length);
        members.forEach((n, i) => {
          const c = cells[i];
          const p = axialToPixel(c.q, c.r, HEX);
          pos.set(n.id, { x: origin.x + p.x, y: origin.y + p.y, q: c.q, r: c.r });
        });
      }
    }
    return pos;
  }, [visible]);

  const maxV = Math.max(...visible.map((n) => metricValue(n, metric)), 1e-9);
  const maxShared = DATA.links[0]?.shared ?? 1;
  const selectedNode = selected ? byId.get(selected) ?? null : null;

  const ranked = useMemo(() => {
    return [...DATA.nodes]
      .map((n) => ({ ...n, value: metricValue(n, metric), dens: densityOf(n) }))
      .sort((a, b) => b.value - a.value);
  }, [metric]);

  const regionTotals = useMemo(() => {
    return REGIONS.map((r) => {
      const ns = DATA.nodes.filter((n) => n.region === r.id);
      return {
        ...r,
        n: ns.length,
        listed: ns.reduce((s, n) => s + n.listed, 0),
        covered: ns.reduce((s, n) => s + n.covered, 0),
        annotated: ns.reduce((s, n) => s + n.annotated, 0),
      };
    });
  }, []);

  function tokenLabel(n: Node): string {
    if (metric === "density") return `${Math.round(densityOf(n) * 100)}`;
    return String(Math.round(metricValue(n, metric)));
  }

  function fillOpacity(n: Node): number {
    const v = metricValue(n, metric);
    if (metric === "density") return 0.3 + 0.65 * v;
    const t = Math.log1p(v) / Math.log1p(maxV);
    return 0.28 + 0.65 * t;
  }

  const boardStyle: CSSProperties = {
    width: "100%",
    background: theme.bg.editor,
    border: `1px solid ${theme.stroke.secondary}`,
    borderRadius: 8,
    overflow: "hidden",
  };

  return (
    <Stack gap={20}>
      <Stack gap={6}>
        <H1>Proteomics Catan board</H1>
        <Text tone="secondary">
          Abstract hex board (not a geographic map). Countries are resource
          hexes; co-authorship links are Catan-style roads. Tile numbers encode
          strength. Source: NordicSDRF tables · 2026-11-30.
        </Text>
      </Stack>

      <Grid columns={4} gap={12}>
        <Stat value={String(visible.length)} label="Hexes on board" />
        <Stat
          value={String(DATA.links.length)}
          label="Co-auth roads"
        />
        <Stat
          value={String(DATA.links.reduce((s, l) => s + l.shared, 0))}
          label="Shared datasets on roads"
        />
        <Stat
          value={String(DATA.nodes.reduce((s, n) => s + n.covered, 0))}
          label="Covered PXDs (all)"
        />
      </Grid>

      <Row gap={16} style={{ flexWrap: "wrap", alignItems: "flex-end" }}>
        <Stack gap={4}>
          <Text weight="medium">Hex number =</Text>
          <Select
            value={metric}
            onChange={(v) => setMetric(v as Metric)}
            options={[
              { value: "covered", label: "Covered (annotated + corpus)" },
              { value: "listed", label: "Listed PXDs" },
              { value: "density", label: "Density % (covered / listed)" },
            ]}
          />
        </Stack>
        <Stack gap={4}>
          <Text weight="medium">Empty hexes</Text>
          <Toggle checked={showEmpty} onChange={setShowEmpty} />
        </Stack>
      </Row>

      <Row gap={8} style={{ flexWrap: "wrap" }}>
        {REGIONS.map((r) => (
          <Row key={r.id} gap={6} style={{ alignItems: "center" }}>
            <span
              style={{
                width: 12,
                height: 12,
                background: regionColor[r.id],
                display: "inline-block",
                clipPath:
                  "polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%)",
              }}
            />
            <Text size="small">{r.label}</Text>
          </Row>
        ))}
        <Row gap={6} style={{ alignItems: "center" }}>
          <span
            style={{
              width: 22,
              height: 5,
              background: theme.accent.primary,
              display: "inline-block",
              borderRadius: 2,
            }}
          />
          <Text size="small">Co-authorship road (width ∝ shared datasets)</Text>
        </Row>
      </Row>

      <div style={boardStyle}>
        <svg
          viewBox={`0 0 ${W} ${H}`}
          width="100%"
          role="img"
          aria-label="Catan-style hex board with co-authorship roads"
        >
          <rect x={0} y={0} width={W} height={H} fill={theme.fill.tertiary} />

          {/* Island labels */}
          {REGIONS.map((r) => {
            const o = ISLAND_ORIGIN[r.id];
            const has = visible.some((n) => n.region === r.id);
            if (!has) return null;
            return (
              <text
                key={`lbl-${r.id}`}
                x={o.x}
                y={o.y - HEX * 2.2}
                textAnchor="middle"
                fontSize={11}
                fontWeight={500}
                fill={theme.text.secondary}
              >
                {r.label}
              </text>
            );
          })}

          {/* Roads under hexes */}
          {DATA.links.map((l) => {
            const pa = layout.get(l.a);
            const pb = layout.get(l.b);
            if (!pa || !pb) return null;
            const ep = roadEndpoints(pa.x, pa.y, pb.x, pb.y, HEX);
            const t = l.shared / maxShared;
            const sw = 5 + 10 * t;
            const key = `${l.a}|${l.b}`;
            const active = selectedRoad === key || selected === l.a || selected === l.b;
            return (
              <g
                key={key}
                style={{ cursor: "pointer" }}
                onClick={() =>
                  setSelectedRoad((cur) => (cur === key ? null : key))
                }
              >
                {/* road bed */}
                <line
                  x1={ep.x1}
                  y1={ep.y1}
                  x2={ep.x2}
                  y2={ep.y2}
                  stroke={theme.bg.elevated}
                  strokeWidth={sw + 4}
                  strokeLinecap="round"
                />
                <line
                  x1={ep.x1}
                  y1={ep.y1}
                  x2={ep.x2}
                  y2={ep.y2}
                  stroke={theme.accent.primary}
                  strokeWidth={sw}
                  strokeLinecap="round"
                  opacity={active ? 1 : 0.9}
                />
                {/* tiny pip count at midpoint */}
                <circle
                  cx={(ep.x1 + ep.x2) / 2}
                  cy={(ep.y1 + ep.y2) / 2}
                  r={8}
                  fill={theme.bg.elevated}
                  stroke={theme.accent.primary}
                  strokeWidth={1.5}
                />
                <text
                  x={(ep.x1 + ep.x2) / 2}
                  y={(ep.y1 + ep.y2) / 2 + 3}
                  textAnchor="middle"
                  fontSize={8}
                  fontWeight={500}
                  fill={theme.text.primary}
                >
                  {l.shared}
                </text>
              </g>
            );
          })}

          {/* Hex tiles */}
          {visible.map((n) => {
            const p = layout.get(n.id);
            if (!p) return null;
            const isSel = selected === n.id;
            const fill = regionColor[n.region] ?? theme.fill.primary;
            return (
              <g
                key={n.id}
                style={{ cursor: "pointer" }}
                onClick={() => setSelected(isSel ? null : n.id)}
              >
                <polygon
                  points={hexPoints(p.x, p.y, HEX - 1)}
                  fill={fill}
                  fillOpacity={fillOpacity(n)}
                  stroke={isSel ? theme.accent.primary : theme.stroke.primary}
                  strokeWidth={isSel ? 2.5 : 1.25}
                />
                {/* number token */}
                <circle
                  cx={p.x}
                  cy={p.y - 2}
                  r={11}
                  fill={theme.bg.elevated}
                  stroke={theme.stroke.secondary}
                  strokeWidth={1}
                />
                <text
                  x={p.x}
                  y={p.y + 2}
                  textAnchor="middle"
                  fontSize={10}
                  fontWeight={500}
                  fill={theme.text.primary}
                >
                  {tokenLabel(n)}
                </text>
                <text
                  x={p.x}
                  y={p.y + HEX * 0.62}
                  textAnchor="middle"
                  fontSize={8}
                  fill={theme.text.primary}
                >
                  {n.name.length > 11 ? n.name.slice(0, 10) + "…" : n.name}
                </text>
              </g>
            );
          })}
        </svg>
      </div>

      <Text size="small" tone="tertiary">
        Roads are Nordic co-authorship only (authorship tables). Width and the
        pip on each road are shared-dataset counts. Other region islands have
        hexes but no roads yet. Click a road or hex for detail.
      </Text>

      <Grid columns={2} gap={16}>
        <Card>
          <CardHeader>Selected</CardHeader>
          <CardBody>
            {selectedRoad && !selectedNode ? (
              <Stack gap={8}>
                {(() => {
                  const [a, b] = selectedRoad.split("|");
                  const l = DATA.links.find(
                    (x) => x.a === a && x.b === b
                  );
                  return (
                    <>
                      <H2>
                        Road: {byId.get(a)?.name} — {byId.get(b)?.name}
                      </H2>
                      <Stat
                        value={String(l?.shared ?? 0)}
                        label="Shared datasets (co-authorship)"
                      />
                    </>
                  );
                })()}
              </Stack>
            ) : selectedNode ? (
              <Stack gap={10}>
                <Row gap={8} style={{ alignItems: "center" }}>
                  <H2>{selectedNode.name}</H2>
                  <Pill tone="neutral">
                    {selectedNode.region.replace("_", " ")}
                  </Pill>
                  <Pill tone="neutral">{selectedNode.status}</Pill>
                </Row>
                <Grid columns={3} gap={8}>
                  <Stat value={String(selectedNode.listed)} label="Listed" />
                  <Stat
                    value={String(selectedNode.annotated)}
                    label="Annotated"
                  />
                  <Stat
                    value={String(selectedNode.in_corpus)}
                    label="In corpus"
                  />
                  <Stat value={String(selectedNode.covered)} label="Covered" />
                  <Stat value={String(selectedNode.todo)} label="Todo" />
                  <Stat
                    value={`${Math.round(densityOf(selectedNode) * 100)}%`}
                    label="Density"
                  />
                </Grid>
                {DATA.links.some(
                  (l) => l.a === selectedNode.id || l.b === selectedNode.id
                ) && (
                  <Stack gap={4}>
                    <H3>Roads from here</H3>
                    {DATA.links
                      .filter(
                        (l) =>
                          l.a === selectedNode.id || l.b === selectedNode.id
                      )
                      .map((l) => {
                        const other = l.a === selectedNode.id ? l.b : l.a;
                        return (
                          <Text key={`${l.a}-${l.b}`}>
                            Road to {byId.get(other)?.name}: {l.shared} shared
                          </Text>
                        );
                      })}
                  </Stack>
                )}
              </Stack>
            ) : (
              <Text tone="secondary">Click a hex or a road.</Text>
            )}
          </CardBody>
        </Card>

        <Card>
          <CardHeader>Region pools</CardHeader>
          <CardBody>
            <Table
              headers={["Region", "Countries", "Listed", "Covered", "Annotated"]}
              rows={regionTotals.map((r) => [
                r.label,
                String(r.n),
                String(r.listed),
                String(r.covered),
                String(r.annotated),
              ])}
            />
          </CardBody>
        </Card>
      </Grid>

      <Divider />

      <Stack gap={8}>
        <H2>Co-authorship roads</H2>
        <Table
          headers={["From", "To", "Shared datasets"]}
          rows={DATA.links.map((l) => [
            byId.get(l.a)?.name ?? l.a,
            byId.get(l.b)?.name ?? l.b,
            String(l.shared),
          ])}
        />
      </Stack>

      <Stack gap={8}>
        <H2>Strongest hexes</H2>
        <Table
          headers={["Country", "Region", "Listed", "Covered", "Density"]}
          rows={ranked.slice(0, 12).map((n) => [
            n.name,
            n.region.replace("_", " "),
            String(n.listed),
            String(n.covered),
            `${Math.round(n.dens * 100)}%`,
          ])}
        />
      </Stack>
    </Stack>
  );
}
