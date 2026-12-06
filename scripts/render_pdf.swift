import Foundation
import PDFKit
import AppKit

// Usage: render_pdf <input.pdf> <output_dir> [dpi]
let args = CommandLine.arguments
guard args.count >= 3 else {
    fputs("Usage: render_pdf <input.pdf> <output_dir> [dpi]\n", stderr)
    exit(1)
}

let pdfPath = args[1]
let outDir = args[2]
let dpi = args.count >= 4 ? (Double(args[3]) ?? 150.0) : 150.0

guard let doc = PDFDocument(url: URL(fileURLWithPath: pdfPath)) else {
    fputs("ERROR: Could not open PDF: \(pdfPath)\n", stderr)
    exit(2)
}

let pageCount = doc.pageCount
print("PAGES:\(pageCount)")

let fm = FileManager.default
try? fm.createDirectory(atPath: outDir, withIntermediateDirectories: true)

for idx in 0..<pageCount {
    guard let page = doc.page(at: idx) else { continue }
    let box = page.bounds(for: .mediaBox)
    let wMM = box.width * 25.4 / 72.0
    let hMM = box.height * 25.4 / 72.0
    print(String(format: "PAGE:%d:%.1fx%.1f", idx + 1, wMM, hMM))

    let scale = CGFloat(dpi / 72.0)
    let pxW = Int(round(box.width * scale))
    let pxH = Int(round(box.height * scale))

    guard let colorSpace = CGColorSpace(name: CGColorSpace.sRGB),
          let ctx = CGContext(
              data: nil,
              width: pxW,
              height: pxH,
              bitsPerComponent: 8,
              bytesPerRow: 0,
              space: colorSpace,
              bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue
          ) else {
        fputs("ERROR: Could not create CGContext\n", stderr)
        exit(3)
    }

    ctx.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
    ctx.fill(CGRect(x: 0, y: 0, width: pxW, height: pxH))
    ctx.scaleBy(x: scale, y: scale)
    ctx.translateBy(x: -box.origin.x, y: -box.origin.y)
    page.draw(with: .mediaBox, to: ctx)

    guard let cgImage = ctx.makeImage() else {
        fputs("ERROR: Could not render image for page \(idx + 1)\n", stderr)
        exit(4)
    }

    let rep = NSBitmapImageRep(cgImage: cgImage)
    guard let pngData = rep.representation(using: .png, properties: [:]) else {
        fputs("ERROR: Could not encode PNG for page \(idx + 1)\n", stderr)
        exit(5)
    }

    let outPath = (outDir as NSString).appendingPathComponent("page_\(idx + 1).png")
    try pngData.write(to: URL(fileURLWithPath: outPath))
}
