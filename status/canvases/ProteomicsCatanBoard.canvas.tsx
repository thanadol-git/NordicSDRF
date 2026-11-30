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
  lon: number;
  lat: number;
  listed: number;
  annotated: number;
  in_corpus: number;
  covered: number;
  todo: number;
  blocked: number;
  sandbox: number;
};
type Link = { a: string; b: string; shared: number };
const DATA: { nodes: Node[]; links: Link[] } = {"nodes": [{"id": "sweden", "name": "Sweden", "region": "nordic", "status": "in_progress", "lon": 15, "lat": 62, "listed": 597, "annotated": 297, "in_corpus": 126, "covered": 423, "todo": 0, "blocked": 171, "sandbox": 3}, {"id": "denmark", "name": "Denmark", "region": "nordic", "status": "in_progress", "lon": 10, "lat": 56, "listed": 959, "annotated": 495, "in_corpus": 352, "covered": 847, "todo": 0, "blocked": 103, "sandbox": 9}, {"id": "norway", "name": "Norway", "region": "nordic", "status": "in_progress", "lon": 8, "lat": 61, "listed": 348, "annotated": 229, "in_corpus": 83, "covered": 312, "todo": 0, "blocked": 32, "sandbox": 4}, {"id": "finland", "name": "Finland", "region": "nordic", "status": "in_progress", "lon": 26, "lat": 64, "listed": 194, "annotated": 102, "in_corpus": 66, "covered": 168, "todo": 0, "blocked": 26, "sandbox": 0}, {"id": "iceland", "name": "Iceland", "region": "nordic", "status": "in_progress", "lon": -19, "lat": 65, "listed": 6, "annotated": 4, "in_corpus": 0, "covered": 4, "todo": 0, "blocked": 2, "sandbox": 0}, {"id": "singapore", "name": "Singapore", "region": "sea", "status": "in_progress", "lon": 104, "lat": 1.3, "listed": 263, "annotated": 33, "in_corpus": 103, "covered": 136, "todo": 100, "blocked": 24, "sandbox": 3}, {"id": "thailand", "name": "Thailand", "region": "sea", "status": "in_progress", "lon": 101, "lat": 15, "listed": 94, "annotated": 36, "in_corpus": 33, "covered": 69, "todo": 0, "blocked": 14, "sandbox": 11}, {"id": "malaysia", "name": "Malaysia", "region": "sea", "status": "in_progress", "lon": 102, "lat": 4, "listed": 44, "annotated": 9, "in_corpus": 18, "covered": 27, "todo": 0, "blocked": 9, "sandbox": 8}, {"id": "vietnam", "name": "Vietnam", "region": "sea", "status": "in_progress", "lon": 108, "lat": 16, "listed": 5, "annotated": 1, "in_corpus": 2, "covered": 3, "todo": 0, "blocked": 2, "sandbox": 0}, {"id": "philippines", "name": "Philippines", "region": "sea", "status": "in_progress", "lon": 122, "lat": 12, "listed": 3, "annotated": 3, "in_corpus": 0, "covered": 3, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "indonesia", "name": "Indonesia", "region": "sea", "status": "not_started", "lon": 118, "lat": -2, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "myanmar", "name": "Myanmar", "region": "sea", "status": "not_started", "lon": 96, "lat": 21, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "laos", "name": "Laos", "region": "sea", "status": "not_started", "lon": 103, "lat": 18, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "cambodia", "name": "Cambodia", "region": "sea", "status": "not_started", "lon": 105, "lat": 12, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "brunei", "name": "Brunei", "region": "sea", "status": "not_started", "lon": 115, "lat": 5, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "timor_leste", "name": "Timor-Leste", "region": "sea", "status": "not_started", "lon": 126, "lat": -9, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "india", "name": "India", "region": "south_asia", "status": "in_progress", "lon": 78, "lat": 22, "listed": 384, "annotated": 1, "in_corpus": 195, "covered": 196, "todo": 188, "blocked": 0, "sandbox": 0}, {"id": "pakistan", "name": "Pakistan", "region": "south_asia", "status": "in_progress", "lon": 69, "lat": 30, "listed": 13, "annotated": 1, "in_corpus": 11, "covered": 12, "todo": 0, "blocked": 1, "sandbox": 0}, {"id": "nepal", "name": "Nepal", "region": "south_asia", "status": "in_progress", "lon": 84, "lat": 28, "listed": 1, "annotated": 1, "in_corpus": 0, "covered": 1, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "sri_lanka", "name": "Sri Lanka", "region": "south_asia", "status": "in_progress", "lon": 81, "lat": 7, "listed": 7, "annotated": 3, "in_corpus": 4, "covered": 7, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "bangladesh", "name": "Bangladesh", "region": "south_asia", "status": "not_started", "lon": 90, "lat": 24, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "bhutan", "name": "Bhutan", "region": "south_asia", "status": "not_started", "lon": 90.5, "lat": 27.5, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "maldives", "name": "Maldives", "region": "south_asia", "status": "not_started", "lon": 73, "lat": 3.2, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "afghanistan", "name": "Afghanistan", "region": "south_asia", "status": "not_started", "lon": 66, "lat": 34, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "israel", "name": "Israel", "region": "middle_east", "status": "in_progress", "lon": 35, "lat": 31.5, "listed": 443, "annotated": 2, "in_corpus": 240, "covered": 242, "todo": 201, "blocked": 0, "sandbox": 0}, {"id": "turkey", "name": "Turkey", "region": "middle_east", "status": "scoped", "lon": 35, "lat": 39, "listed": 53, "annotated": 0, "in_corpus": 23, "covered": 23, "todo": 30, "blocked": 0, "sandbox": 0}, {"id": "saudi_arabia", "name": "Saudi Arabia", "region": "middle_east", "status": "scoped", "lon": 45, "lat": 24, "listed": 54, "annotated": 0, "in_corpus": 17, "covered": 17, "todo": 37, "blocked": 0, "sandbox": 0}, {"id": "egypt", "name": "Egypt", "region": "middle_east", "status": "scoped", "lon": 30, "lat": 27, "listed": 33, "annotated": 0, "in_corpus": 20, "covered": 20, "todo": 13, "blocked": 0, "sandbox": 0}, {"id": "iran", "name": "Iran", "region": "middle_east", "status": "in_progress", "lon": 53, "lat": 32, "listed": 15, "annotated": 0, "in_corpus": 6, "covered": 6, "todo": 8, "blocked": 1, "sandbox": 0}, {"id": "uae", "name": "United Arab Emirates", "region": "middle_east", "status": "in_progress", "lon": 54, "lat": 24, "listed": 32, "annotated": 1, "in_corpus": 11, "covered": 12, "todo": 20, "blocked": 0, "sandbox": 0}, {"id": "qatar", "name": "Qatar", "region": "middle_east", "status": "in_progress", "lon": 51.5, "lat": 25.3, "listed": 17, "annotated": 5, "in_corpus": 9, "covered": 14, "todo": 0, "blocked": 2, "sandbox": 1}, {"id": "lebanon", "name": "Lebanon", "region": "middle_east", "status": "in_progress", "lon": 35.5, "lat": 33.9, "listed": 2, "annotated": 1, "in_corpus": 1, "covered": 2, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "cyprus", "name": "Cyprus", "region": "middle_east", "status": "in_progress", "lon": 33.4, "lat": 35, "listed": 4, "annotated": 1, "in_corpus": 2, "covered": 3, "todo": 0, "blocked": 1, "sandbox": 0}, {"id": "kuwait", "name": "Kuwait", "region": "middle_east", "status": "scoped", "lon": 47.9, "lat": 29.3, "listed": 6, "annotated": 0, "in_corpus": 6, "covered": 6, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "jordan", "name": "Jordan", "region": "middle_east", "status": "in_progress", "lon": 36.5, "lat": 31.3, "listed": 1, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 1, "sandbox": 0}, {"id": "syria", "name": "Syria", "region": "middle_east", "status": "not_started", "lon": 38.5, "lat": 35, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "iraq", "name": "Iraq", "region": "middle_east", "status": "not_started", "lon": 44, "lat": 33, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "oman", "name": "Oman", "region": "middle_east", "status": "not_started", "lon": 57, "lat": 21, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "yemen", "name": "Yemen", "region": "middle_east", "status": "not_started", "lon": 48, "lat": 15.5, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "bahrain", "name": "Bahrain", "region": "middle_east", "status": "not_started", "lon": 50.6, "lat": 26, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "palestine", "name": "Palestine", "region": "middle_east", "status": "not_started", "lon": 35.2, "lat": 31.9, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "kazakhstan", "name": "Kazakhstan", "region": "central_asia", "status": "scoped", "lon": 66, "lat": 48, "listed": 2, "annotated": 0, "in_corpus": 2, "covered": 2, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "uzbekistan", "name": "Uzbekistan", "region": "central_asia", "status": "not_started", "lon": 64, "lat": 41, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "kyrgyzstan", "name": "Kyrgyzstan", "region": "central_asia", "status": "not_started", "lon": 74.5, "lat": 41, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "tajikistan", "name": "Tajikistan", "region": "central_asia", "status": "not_started", "lon": 71, "lat": 39, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "turkmenistan", "name": "Turkmenistan", "region": "central_asia", "status": "not_started", "lon": 59, "lat": 39, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "australia", "name": "Australia", "region": "oceania", "status": "in_progress", "lon": 134, "lat": -25, "listed": 1209, "annotated": 6, "in_corpus": 495, "covered": 501, "todo": 700, "blocked": 2, "sandbox": 6}, {"id": "new_zealand", "name": "New Zealand", "region": "oceania", "status": "scoped", "lon": 172, "lat": -41, "listed": 97, "annotated": 0, "in_corpus": 38, "covered": 38, "todo": 57, "blocked": 0, "sandbox": 2}, {"id": "papua_new_guinea", "name": "Papua New Guinea", "region": "oceania", "status": "not_started", "lon": 145, "lat": -6, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "fiji", "name": "Fiji", "region": "oceania", "status": "not_started", "lon": 178, "lat": -18, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "samoa", "name": "Samoa", "region": "oceania", "status": "not_started", "lon": -172, "lat": -13.8, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "tonga", "name": "Tonga", "region": "oceania", "status": "not_started", "lon": -175, "lat": -21, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}, {"id": "vanuatu", "name": "Vanuatu", "region": "oceania", "status": "not_started", "lon": 167, "lat": -16, "listed": 0, "annotated": 0, "in_corpus": 0, "covered": 0, "todo": 0, "blocked": 0, "sandbox": 0}], "links": [{"a": "denmark", "b": "sweden", "shared": 643}, {"a": "denmark", "b": "norway", "shared": 201}, {"a": "finland", "b": "norway", "shared": 109}, {"a": "finland", "b": "sweden", "shared": 77}, {"a": "norway", "b": "sweden", "shared": 70}, {"a": "denmark", "b": "finland", "shared": 42}]};

const REGIONS = [
  { id: "nordic", label: "Nordic" },
  { id: "middle_east", label: "Middle East" },
  { id: "south_asia", label: "South Asia" },
  { id: "sea", label: "Southeast Asia" },
  { id: "central_asia", label: "Central Asia" },
  { id: "oceania", label: "Oceania" },
] as const;

const REGION_ADJ: [string, string][] = [
  ["nordic", "middle_east"],
  ["middle_east", "central_asia"],
  ["middle_east", "south_asia"],
  ["central_asia", "south_asia"],
  ["south_asia", "sea"],
  ["sea", "oceania"],
];

type Metric = "covered" | "listed" | "density";

function wrapLon(lon: number): number {
  return lon < -30 ? lon + 360 : lon;
}

function project(lon: number, lat: number, w: number, h: number, pad: number) {
  const x = pad + ((wrapLon(lon) + 30) / 390) * (w - 2 * pad);
  const y = pad + ((75 - lat) / 130) * (h - 2 * pad);
  return { x, y };
}

function hexPoints(cx: number, cy: number, r: number): string {
  const pts: string[] = [];
  for (let i = 0; i < 6; i++) {
    const a = (Math.PI / 180) * (60 * i - 30);
    pts.push(`${cx + r * Math.cos(a)},${cy + r * Math.sin(a)}`);
  }
  return pts.join(" ");
}

function densityOf(n: Node): number {
  return n.listed > 0 ? n.covered / n.listed : 0;
}

function metricValue(n: Node, m: Metric): number {
  if (m === "covered") return n.covered;
  if (m === "listed") return n.listed;
  return densityOf(n);
}

function regionCentroid(nodes: Node[], region: string, w: number, h: number, pad: number) {
  const rs = nodes.filter((n) => n.region === region);
  if (!rs.length) return { x: 0, y: 0 };
  let sx = 0, sy = 0;
  for (const n of rs) {
    const p = project(n.lon, n.lat, w, h, pad);
    sx += p.x; sy += p.y;
  }
  return { x: sx / rs.length, y: sy / rs.length };
}

export default function ProteomicsCatanBoard() {
  const theme = useHostTheme();
  const [metric, setMetric] = useState<Metric>("covered");
  const [selected, setSelected] = useState<string | null>(null);
  const [showRoads, setShowRoads] = useState(true);
  const [showTrade, setShowTrade] = useState(true);

  const W = 960;
  const H = 520;
  const PAD = 36;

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

  const values = DATA.nodes.map((n) => metricValue(n, metric));
  const maxV = Math.max(...values, 1e-9);

  const selectedNode = selected ? byId.get(selected) ?? null : null;

  const ranked = useMemo(() => {
    return [...DATA.nodes]
      .map((n) => ({ ...n, value: metricValue(n, metric), dens: densityOf(n) }))
      .sort((a, b) => b.value - a.value);
  }, [metric]);

  const regionTotals = useMemo(() => {
    return REGIONS.map((r) => {
      const ns = DATA.nodes.filter((n) => n.region === r.id);
      const listed = ns.reduce((s, n) => s + n.listed, 0);
      const covered = ns.reduce((s, n) => s + n.covered, 0);
      const annotated = ns.reduce((s, n) => s + n.annotated, 0);
      return { ...r, n: ns.length, listed, covered, annotated };
    });
  }, []);

  function hexRadius(n: Node): number {
    const v = metricValue(n, metric);
    if (metric === "density") {
      return 10 + 16 * v;
    }
    const t = Math.log1p(v) / Math.log1p(maxV);
    return 9 + 20 * t;
  }

  function fillOpacity(n: Node): number {
    const v = metricValue(n, metric);
    if (metric === "density") return 0.25 + 0.7 * v;
    const t = Math.log1p(v) / Math.log1p(maxV);
    return 0.22 + 0.7 * t;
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
          Campaign countries as resource hexes on a geographic board. Tile size
          and fill encode proteomics strength; Nordic roads are co-authorship
          weight from authorship tables. Source: NordicSDRF city tables · as of
          2026-11-30.
        </Text>
      </Stack>

      <Grid columns={4} gap={12}>
        <Stat value={String(DATA.nodes.length)} label="Countries on board" />
        <Stat
          value={String(DATA.nodes.reduce((s, n) => s + n.listed, 0))}
          label="Listed PXDs (sum)"
        />
        <Stat
          value={String(DATA.nodes.reduce((s, n) => s + n.covered, 0))}
          label="Covered (annotated + corpus)"
        />
        <Stat
          value={String(DATA.links.reduce((s, l) => s + l.shared, 0))}
          label="Nordic co-author edges"
        />
      </Grid>

      <Row gap={12} style={{ flexWrap: "wrap", alignItems: "flex-end" }}>
        <Stack gap={4}>
          <Text weight="medium">Strength metric</Text>
          <Select
            value={metric}
            onChange={(v) => setMetric(v as Metric)}
            options={[
              { value: "covered", label: "Covered (annotated + in corpus)" },
              { value: "listed", label: "Listed PXDs (resource richness)" },
              { value: "density", label: "Coverage density (covered / listed)" },
            ]}
          />
        </Stack>
        <Stack gap={4}>
          <Text weight="medium">Overlays</Text>
          <Row gap={8}>
            <Pill
              tone={showRoads ? "info" : "neutral"}
              active={showRoads}
              onClick={() => setShowRoads((x) => !x)}
            >
              Nordic co-auth roads
            </Pill>
            <Pill
              tone={showTrade ? "info" : "neutral"}
              active={showTrade}
              onClick={() => setShowTrade((x) => !x)}
            >
              Region trade routes
            </Pill>
          </Row>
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
                clipPath: "polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%)",
              }}
            />
            <Text size="small">{r.label}</Text>
          </Row>
        ))}
      </Row>

      <div style={boardStyle}>
        <svg
          viewBox={`0 0 ${W} ${H}`}
          width="100%"
          role="img"
          aria-label="Catan-style geographic board of proteomics strength by country"
        >
          <rect x={0} y={0} width={W} height={H} fill={theme.fill.tertiary} />
          {/* faint lat/lon grid */}
          {[0, 30, 60, 90, 120, 150, 180].map((lon) => {
            const p1 = project(lon, 70, W, H, PAD);
            const p2 = project(lon, -45, W, H, PAD);
            return (
              <line
                key={`v${lon}`}
                x1={p1.x}
                y1={p1.y}
                x2={p2.x}
                y2={p2.y}
                stroke={theme.stroke.tertiary}
                strokeWidth={1}
              />
            );
          })}
          {[-40, -20, 0, 20, 40, 60].map((lat) => {
            const p1 = project(-20, lat, W, H, PAD);
            const p2 = project(190, lat, W, H, PAD);
            return (
              <line
                key={`h${lat}`}
                x1={p1.x}
                y1={p1.y}
                x2={p2.x}
                y2={p2.y}
                stroke={theme.stroke.tertiary}
                strokeWidth={1}
              />
            );
          })}

          {showTrade &&
            REGION_ADJ.map(([a, b]) => {
              const pa = regionCentroid(DATA.nodes, a, W, H, PAD);
              const pb = regionCentroid(DATA.nodes, b, W, H, PAD);
              return (
                <line
                  key={`trade-${a}-${b}`}
                  x1={pa.x}
                  y1={pa.y}
                  x2={pb.x}
                  y2={pb.y}
                  stroke={theme.stroke.primary}
                  strokeWidth={1.5}
                  strokeDasharray="6 5"
                  opacity={0.45}
                />
              );
            })}

          {showRoads &&
            DATA.links.map((l) => {
              const na = byId.get(l.a);
              const nb = byId.get(l.b);
              if (!na || !nb) return null;
              const pa = project(na.lon, na.lat, W, H, PAD);
              const pb = project(nb.lon, nb.lat, W, H, PAD);
              const maxShared = DATA.links[0]?.shared ?? 1;
              const sw = 1.5 + 7 * (l.shared / maxShared);
              return (
                <g key={`road-${l.a}-${l.b}`}>
                  <line
                    x1={pa.x}
                    y1={pa.y}
                    x2={pb.x}
                    y2={pb.y}
                    stroke={theme.accent.primary}
                    strokeWidth={sw}
                    strokeLinecap="round"
                    opacity={0.85}
                  />
                </g>
              );
            })}

          {DATA.nodes.map((n) => {
            const p = project(n.lon, n.lat, W, H, PAD);
            const r = hexRadius(n);
            const isSel = selected === n.id;
            const fill = regionColor[n.region] ?? theme.fill.primary;
            const label =
              metric === "density"
                ? `${Math.round(densityOf(n) * 100)}%`
                : String(Math.round(metricValue(n, metric)));
            return (
              <g
                key={n.id}
                style={{ cursor: "pointer" }}
                onClick={() => setSelected(isSel ? null : n.id)}
              >
                <polygon
                  points={hexPoints(p.x, p.y, r)}
                  fill={fill}
                  fillOpacity={fillOpacity(n)}
                  stroke={isSel ? theme.accent.primary : theme.stroke.primary}
                  strokeWidth={isSel ? 2.5 : 1}
                />
                <circle
                  cx={p.x}
                  cy={p.y}
                  r={Math.max(8, r * 0.42)}
                  fill={theme.bg.elevated}
                  stroke={theme.stroke.secondary}
                  strokeWidth={1}
                />
                <text
                  x={p.x}
                  y={p.y + 3}
                  textAnchor="middle"
                  fontSize={9}
                  fontWeight={500}
                  fill={theme.text.primary}
                >
                  {label}
                </text>
                {r >= 16 && (
                  <text
                    x={p.x}
                    y={p.y + r - 2}
                    textAnchor="middle"
                    fontSize={8}
                    fill={theme.text.secondary}
                  >
                    {n.name.length > 10 ? n.name.slice(0, 9) + "…" : n.name}
                  </text>
                )}
              </g>
            );
          })}
        </svg>
      </div>

      <Text size="small" tone="tertiary">
        Click a hex for detail. Nordic roads use person co-authorship within
        campaign country groups (authorship_people.group); other regions have no
        cross-country co-auth edges in this table yet. Trade routes are schematic
        region-to-region links, not physical borders.
      </Text>

      <Grid columns={2} gap={16}>
        <Card>
          <CardHeader>Selected hex</CardHeader>
          <CardBody>
            {selectedNode ? (
              <Stack gap={10}>
                <Row gap={8} style={{ alignItems: "center" }}>
                  <H2>{selectedNode.name}</H2>
                  <Pill tone="neutral">{selectedNode.region.replace("_", " ")}</Pill>
                  <Pill tone="neutral">{selectedNode.status}</Pill>
                </Row>
                <Grid columns={3} gap={8}>
                  <Stat value={String(selectedNode.listed)} label="Listed" />
                  <Stat value={String(selectedNode.annotated)} label="Annotated" />
                  <Stat value={String(selectedNode.in_corpus)} label="In corpus" />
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
                    <H3>Co-authorship roads</H3>
                    {DATA.links
                      .filter(
                        (l) => l.a === selectedNode.id || l.b === selectedNode.id
                      )
                      .map((l) => {
                        const other = l.a === selectedNode.id ? l.b : l.a;
                        return (
                          <Text key={`${l.a}-${l.b}`}>
                            ↔ {byId.get(other)?.name ?? other}: {l.shared} shared
                            datasets
                          </Text>
                        );
                      })}
                  </Stack>
                )}
              </Stack>
            ) : (
              <Text tone="secondary">Click a country hex on the board.</Text>
            )}
          </CardBody>
        </Card>

        <Card>
          <CardHeader>Region resource pools</CardHeader>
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
        <H2>
          Strongest hexes by{" "}
          {metric === "covered"
            ? "coverage"
            : metric === "listed"
              ? "listed PXDs"
              : "density"}
        </H2>
        <Table
          headers={["Country", "Region", "Listed", "Covered", "Density", "Status"]}
          rows={ranked.slice(0, 12).map((n) => [
            n.name,
            n.region.replace("_", " "),
            String(n.listed),
            String(n.covered),
            `${Math.round(n.dens * 100)}%`,
            n.status,
          ])}
        />
      </Stack>

      {showRoads && (
        <Stack gap={8}>
          <H2>Nordic co-authorship roads</H2>
          <Table
            headers={["From", "To", "Shared datasets"]}
            rows={DATA.links.map((l) => [
              byId.get(l.a)?.name ?? l.a,
              byId.get(l.b)?.name ?? l.b,
              String(l.shared),
            ])}
          />
          <Text size="small" tone="tertiary">
            Edge weight is the sum of shared-dataset counts between authors
            whose campaign group is that country. Authorship tables currently
            cover Nordic labs only.
          </Text>
        </Stack>
      )}
    </Stack>
  );
}
