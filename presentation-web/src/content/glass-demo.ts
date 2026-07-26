export type SeatStatus = "filled" | "flagged" | "buffer" | "blocked";

export type StudentInfo = {
  name: string;
  regNo: string;
  programme: string;
  note?: string;
};

export type Seat = {
  id: string;
  code: string;
  status: SeatStatus;
  student?: StudentInfo;
};

export type Hall = {
  id: string;
  name: string;
  seats: Seat[];
};

export type StatTileData = {
  id: string;
  value: number;
  suffix?: string;
  label: string;
};

const ROSTER: StudentInfo[] = [
  { name: "Aiswarya Menon", regNo: "KTU21CS014", programme: "B.Tech CSE · S6" },
  { name: "Vishnu Prasad", regNo: "KTU21ME027", programme: "B.Tech Mechanical · S6" },
  { name: "Fathima Rasheed", regNo: "KTU21EC009", programme: "B.Tech ECE · S6" },
  { name: "Arjun Suresh", regNo: "KTU21CE033", programme: "B.Tech Civil · S6" },
  { name: "Devika Nair", regNo: "KTU21CS051", programme: "B.Tech CSE · S6" },
  { name: "Muhammed Sinan", regNo: "KTU21EE018", programme: "B.Tech EEE · S6" },
  { name: "Anjali Krishnan", regNo: "KTU21CS022", programme: "B.Tech CSE · S6" },
  { name: "Rahul Dev", regNo: "KTU21ME040", programme: "B.Tech Mechanical · S6" },
];

const HALL_A_PATTERN: SeatStatus[] = [
  "filled", "filled", "buffer", "filled", "filled", "flagged",
  "filled", "blocked", "filled", "filled", "buffer", "filled",
  "flagged", "filled", "filled", "buffer", "filled", "filled",
  "filled", "filled", "flagged", "filled", "filled", "filled",
];

const HALL_B_PATTERN: SeatStatus[] = [
  "filled", "buffer", "filled", "filled", "flagged", "filled",
  "filled", "filled", "buffer", "filled", "blocked", "filled",
  "filled", "flagged", "filled", "buffer", "filled", "filled",
  "filled", "filled", "filled", "flagged", "filled", "filled",
];

const CONFLICT_NOTES = [
  "Originally seated beside a classmate from the same batch — moved two rows back to break the pattern.",
  "Adjacent seat shared the same subject code — swapped with the next hall's buffer seat.",
  "Would have sat directly behind a repeat-offender pair from the last exam — reseated on the aisle.",
];

function buildHall(id: string, name: string, pattern: SeatStatus[]): Hall {
  const columns = ["A", "B", "C", "D", "E", "F"];
  let studentIndex = 0;
  let conflictIndex = 0;

  const seats: Seat[] = pattern.map((status, i) => {
    const row = Math.floor(i / columns.length) + 1;
    const col = columns[i % columns.length];
    const code = `${col}${row}`;

    if (status === "filled" || status === "flagged") {
      const student = ROSTER[studentIndex % ROSTER.length];
      studentIndex += 1;
      if (status === "flagged") {
        const note = CONFLICT_NOTES[conflictIndex % CONFLICT_NOTES.length];
        conflictIndex += 1;
        return { id: `${id}-${code}`, code, status, student: { ...student, note } };
      }
      return { id: `${id}-${code}`, code, status, student };
    }

    return { id: `${id}-${code}`, code, status };
  });

  return { id, name, seats };
}

export const halls: Hall[] = [
  buildHall("hall-a", "Hall A — CS Block", HALL_A_PATTERN),
  buildHall("hall-b", "Hall B — Main Block", HALL_B_PATTERN),
];

export const glassStats: StatTileData[] = [
  { id: "seated", value: 1842, label: "Students Seated" },
  { id: "conflicts", value: 96, label: "Conflicts Avoided" },
  { id: "halls", value: 12, suffix: "/12", label: "Halls Ready" },
];

export const seatStatusLegend: { status: SeatStatus; label: string }[] = [
  { status: "filled", label: "Allocated" },
  { status: "flagged", label: "Conflict resolved" },
  { status: "buffer", label: "Spacing buffer" },
  { status: "blocked", label: "Excluded seat" },
];
