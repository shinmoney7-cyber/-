// 납품 대본(.md)을 Word(.docx)로 만든다. A4 가로, 버전별 대본 표 아래에 장면 시안 이미지 줄.
//
//     NODE_PATH=$(npm root -g) node docs/beauty-shorts/build_docx.js
const fs = require('fs');
const path = require('path');
const { Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell, WidthType, ImageRun,
  AlignmentType, BorderStyle, PageOrientation, ShadingType } = require('docx');

const HERE = __dirname;
const MD = path.join(HERE, 'shinjh-serum-01_납품대본.md');
const OUT = path.join(HERE, 'shinjh-serum-01_납품대본.docx');
const FRAMES = path.join(HERE, 'examples', 'frames');
const FONT = 'Malgun Gothic';
const CONTENT_W = 15398; // A4 가로, 여백 720 twip
const INK = '4A1236', ACCENT = '8E244D', MUTED = '74636B', LINE = 'B3869E';

function runs(text, o = {}) {
  const out = [];
  for (const part of text.split(/(\*\*[^*]+\*\*|`[^`]+`)/)) {
    if (!part) continue;
    if (part.startsWith('**')) out.push(new TextRun({ text: part.slice(2, -2), bold: true, font: FONT, size: o.size || 20, color: o.color || INK }));
    else if (part.startsWith('`')) out.push(new TextRun({ text: part.slice(1, -1), font: FONT, size: o.size || 20, color: 'C2185B' }));
    else out.push(new TextRun({ text: part, bold: o.bold, italics: o.italics, font: FONT, size: o.size || 20, color: o.color || INK }));
  }
  return out;
}
const border = { style: BorderStyle.SINGLE, size: 4, color: LINE };
function table(rows) {
  const cells = rows.map(r => r.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map(c => c.trim()));
  const header = cells[0], body = cells.slice(2), n = header.length;
  const lens = header.map((_, j) => Math.max(...cells.filter((_, i) => i !== 1).map(r => (r[j] || '').length)));
  const tot = lens.reduce((a, b) => a + Math.min(b, 60) + 4, 0);
  const cw = lens.map(l => Math.floor(CONTENT_W * (Math.min(l, 60) + 4) / tot));
  const mk = (r, head) => new TableRow({ tableHeader: head, cantSplit: true, children: Array.from({ length: n }, (_, j) => new TableCell({
    width: { size: cw[j], type: WidthType.DXA }, borders: { top: border, bottom: border, left: border, right: border },
    shading: head ? { type: ShadingType.CLEAR, fill: 'F8E1EA', color: 'auto' } : undefined,
    margins: { top: 50, bottom: 50, left: 80, right: 80 },
    children: [new Paragraph({ children: runs(r[j] || '', { size: 18, bold: head || undefined }) })] })) });
  return new Table({ width: { size: CONTENT_W, type: WidthType.DXA }, columnWidths: cw, rows: [mk(header, true), ...body.map(r => mk(r, false))] });
}
function frameStrip(v, times) {
  const noB = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
  const cw = Math.floor(CONTENT_W / 7), imgW = 110, imgH = 196;
  const cell = k => new TableCell({ borders: { top: noB, bottom: noB, left: noB, right: noB }, width: { size: cw, type: WidthType.DXA },
    children: k < times.length && fs.existsSync(path.join(FRAMES, `${v}${k + 1}.jpg`)) ? [
      new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: 'jpg', data: fs.readFileSync(path.join(FRAMES, `${v}${k + 1}.jpg`)), transformation: { width: imgW, height: imgH } })] }),
      new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: `${k + 1}번 · ${times[k]}`, font: FONT, size: 16, color: MUTED })] })] : [new Paragraph({})] });
  const n = Math.min(7, times.length), rows = [];
  for (let r = 0; r < times.length; r += 7) rows.push(new TableRow({ children: Array.from({ length: n }, (_, j) => cell(r + j)) }));
  return [new Paragraph({ spacing: { before: 120, after: 60 }, children: [new TextRun({ text: `${v}안 장면 시안 — 얼굴 장면은 고정 모델 실사, 제품·손 장면은 일러스트`, font: FONT, bold: true, size: 19, color: ACCENT })] }),
    new Table({ width: { size: cw * n, type: WidthType.DXA }, columnWidths: Array(n).fill(cw), rows }), new Paragraph({})];
}

const src = fs.readFileSync(MD, 'utf8').split('\n');
const children = [new Paragraph({ spacing: { after: 120 }, children: [new TextRun({ text: ' 1차 샘플 ', font: FONT, bold: true, size: 24, color: 'FFFFFF', shading: { type: ShadingType.CLEAR, fill: 'AE2F5A', color: 'auto' } }), new TextRun({ text: '   수분 세럼 ABC · shinjh-serum-01 · 실제 상품 정보 확정 전 시안', font: FONT, size: 18, color: MUTED })] })];
let curV = null, i = 0;
while (i < src.length) {
  const l = src[i];
  if (l.startsWith('|')) {
    const rows = []; while (i < src.length && src[i].startsWith('|')) rows.push(src[i++]);
    children.push(table(rows), new Paragraph({}));
    if (curV) { children.push(...frameStrip(curV, rows.slice(2).map(r => r.replace(/^\|/, '').split('|')[0].trim().split('–')[0]))); curV = null; }
    continue;
  }
  if (l.startsWith('```')) {
    i++; while (i < src.length && !src[i].startsWith('```')) children.push(new Paragraph({ shading: { type: ShadingType.CLEAR, fill: 'F4F1F2', color: 'auto' }, children: [new TextRun({ text: src[i++], font: FONT, size: 18, color: INK })] }));
    i++; continue;
  }
  const chk = l.match(/^\s*- \[ \] (.*)/), li = l.match(/^(\s*)- (.*)/);
  if (chk) children.push(new Paragraph({ children: runs('☐  ' + chk[1]) }));
  else if (li) children.push(new Paragraph({ bullet: { level: li[1].length ? 1 : 0 }, children: runs(li[2]) }));
  else if (l.startsWith('# ')) children.push(new Paragraph({ heading: HeadingLevel.TITLE, spacing: { after: 120 }, children: runs(l.slice(2), { size: 36, bold: true, color: ACCENT }) }));
  else if (l.startsWith('## ')) { const m = l.match(/^## \d+\. ([A-FHLI])안/); curV = m ? m[1] : null; children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: !!m, spacing: { before: 240, after: 120 }, children: runs(l.slice(3), { size: 28, bold: true, color: ACCENT }) })); }
  else if (l.startsWith('### ')) children.push(new Paragraph({ heading: HeadingLevel.HEADING_2, spacing: { before: 160, after: 80 }, children: runs(l.slice(4), { size: 23, bold: true, color: ACCENT }) }));
  else if (l.startsWith('> ')) children.push(new Paragraph({ indent: { left: 240 }, border: { left: { style: BorderStyle.SINGLE, size: 12, color: 'D81B60', space: 8 } }, children: runs(l.slice(2), { italics: true, color: '6A2A4F' }) }));
  else if (l.startsWith('---')) children.push(new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: 'D6A9BF', space: 4 } } }));
  else if (l.trim()) children.push(new Paragraph({ spacing: { after: 60 }, children: runs(l) }));
  i++;
}
const doc = new Document({ styles: { default: { document: { run: { font: FONT } } } },
  sections: [{ properties: { page: { size: { orientation: PageOrientation.LANDSCAPE, width: 11906, height: 16838 }, margin: { top: 720, bottom: 720, left: 720, right: 720 } } }, children }] });
Packer.toBuffer(doc).then(b => { fs.writeFileSync(OUT, b); console.log(OUT); });
