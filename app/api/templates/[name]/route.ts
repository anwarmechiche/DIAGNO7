import { NextResponse } from 'next/server'
import { promises as fs } from 'fs'
import path from 'path'

type TemplateName = 'invoice' | 'delivery'

const templateFiles: Record<TemplateName, string> = {
  invoice: 'invoice.html',
  delivery: 'delivery.html',
}

const templatesDir = path.join(process.cwd(), 'components', 'Merchant', 'templates', 'html')

export async function GET(
  _request: Request,
  { params }: { params: { name?: string } }
) {
  const name = params?.name as TemplateName | undefined
  if (!name || !(name in templateFiles)) {
    return NextResponse.json({ error: 'Modèle introuvable' }, { status: 404 })
  }

  const filePath = path.join(templatesDir, templateFiles[name])

  try {
    const html = await fs.readFile(filePath, 'utf-8')
    return new NextResponse(html, {
      headers: {
        'Content-Type': 'text/html; charset=utf-8',
      },
    })
  } catch (error) {
    return NextResponse.json(
      { error: 'Impossible de charger le modèle demandé', detail: (error as Error).message },
      { status: 500 }
    )
  }
}
