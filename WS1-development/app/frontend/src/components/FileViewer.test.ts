import { describe, expect, it } from "vitest";

import { parseCsv, previewKind } from "./FileViewer";

describe("in-app file viewer", () => {
  it("chooses a preview by file type", () => {
    expect(previewKind("report.PDF")).toBe("pdf");
    expect(previewKind("x", "application/pdf")).toBe("pdf");
    expect(previewKind("photo.jpeg")).toBe("image");
    expect(previewKind("rows.csv")).toBe("csv");
    expect(previewKind("notes.txt")).toBe("text");
    expect(previewKind("plan.docx")).toBe("none");
    expect(previewKind("sheet.xlsx")).toBe("none");
  });

  it("reads CSV with quotes, commas and line breaks inside cells", () => {
    const rows = parseCsv('code,name\r\nA-001,"Mobile app, Android"\nA-002,"Line one\nline two"\nA-003,"Say ""hi"""\n');
    expect(rows).toEqual([
      ["code", "name"],
      ["A-001", "Mobile app, Android"],
      ["A-002", "Line one\nline two"],
      ["A-003", 'Say "hi"'],
    ]);
    expect(parseCsv("a\nb\nc\nd", 2)).toHaveLength(2);
  });
});
