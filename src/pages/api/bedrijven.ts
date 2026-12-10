import type { APIRoute } from 'astro'
import nodemailer from 'nodemailer'
import { normalizarTelefono } from '../../lib/telefono'
import {
  asignarEtiqueta,
  camposDePersona,
  crearOBuscarContacto,
  escribirCampos,
  leerEnv,
  relojDe,
  resolverEtiqueta,
} from '../../lib/systeme'

export const prerender = false

/**
 * Formularios de /bedrijven (10/12/2026): «Contact» (aanvraag) y el dossier.
 *
 * Dos destinos, cada uno en blando:
 * 1. Un correo a info@holandesnawar.com con todo (el mismo Gmail que
 *    /api/contact, `GMAIL_APP_PASSWORD`). Es por donde el equipo se entera.
 * 2. El contacto en systeme.io con la etiqueta «Bedrijven - aanvraag» o
 *    «Bedrijven - dossier». Son etiquetas nuevas, sin ninguna regla ni
 *    campaña colgada: no disparan nada. Sirven para tenerlos en la lista.
 *
 * Nunca devuelve error al navegador si fallan los dos destinos de fuera: el
 * fallo va al log (mismo criterio que /api/solicitud).
 */

const ONDERWERPEN: Record<string, string> = {
  voorstel: 'Een voorstel op maat',
  dossier: 'Het dossier ontvangen',
  subsidie: 'Subsidie uitzoeken',
  anders: 'Iets anders',
}

const corto = (v: unknown, n = 200) => (v ?? '').toString().trim().slice(0, n)

export const POST: APIRoute = async ({ request }) => {
  const body = await request.json().catch(() => null)
  if (corto(body?.website)) return json({ success: true })

  const email = corto(body?.email, 160).toLowerCase()
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return json({ error: 'E-mailadres ongeldig' }, 400)

  const onderwerp = ONDERWERPEN[corto(body?.onderwerp, 20)] ? corto(body?.onderwerp, 20) : 'voorstel'
  const d = {
    onderwerp,
    organisatie: corto(body?.organisatie, 160),
    naam: corto(body?.naam, 120),
    email,
    telefoon: normalizarTelefono(corto(body?.telefoon, 40)),
    plaats: corto(body?.plaats, 120),
    aantal: corto(body?.aantal, 30),
    sector: corto(body?.sector, 120),
    vraag: corto(body?.vraag, 3000),
  }
  if (!d.naam || !d.organisatie) return json({ error: 'Naam en organisatie zijn verplicht' }, 400)

  await Promise.allSettled([mandarCorreo(d), aSysteme(d)])
  return json({ success: true })
}

async function mandarCorreo(d: Record<string, string>) {
  const pass = leerEnv('GMAIL_APP_PASSWORD')
  if (!pass) {
    console.error('[bedrijven] GMAIL_APP_PASSWORD falta: no sale el correo de', d.email)
    return
  }
  const filas: [string, string][] = [
    ['Qué quiere', ONDERWERPEN[d.onderwerp]],
    ['Empresa', d.organisatie],
    ['Nombre', d.naam],
    ['Correo', d.email],
    ['Teléfono', d.telefoon],
    ['Ciudad', d.plaats],
    ['Empleados', d.aantal],
    ['Sector', d.sector],
  ].filter(([, v]) => v) as [string, string][]
  const extra = d.onderwerp === 'dossier' ? '<p style="color:#8A6A2A;background:#FFFBF2;padding:12px 16px;border-radius:10px;">Ha pedido el dossier: mándaselo si la web aún no lo descarga sola.</p>' : ''
  try {
    const t = nodemailer.createTransport({ service: 'gmail', auth: { user: 'holandesnawar@gmail.com', pass } })
    await t.sendMail({
      from: '"Holandés Nawar" <holandesnawar@gmail.com>',
      to: 'info@holandesnawar.com',
      replyTo: d.email,
      subject: `Empresa: ${d.organisatie} · ${ONDERWERPEN[d.onderwerp]}`,
      html: `<div style="font-family:sans-serif;max-width:600px;margin:0 auto;padding:28px;">
        <h2 style="color:#1D0084;margin:0 0 16px;">Nueva solicitud de empresa (/bedrijven)</h2>${extra}
        <table style="width:100%;border-collapse:collapse;">${filas
          .map(([k, v]) => `<tr><td style="padding:8px 0;color:#6b7280;font-size:13px;width:110px;">${esc(k)}</td><td style="padding:8px 0;font-size:15px;color:#111827;">${esc(v)}</td></tr>`)
          .join('')}</table>
        ${d.vraag ? `<div style="margin-top:16px;background:#f3f4f6;border-radius:12px;padding:16px;white-space:pre-wrap;font-size:15px;">${esc(d.vraag)}</div>` : ''}
      </div>`,
    })
  } catch (e) {
    console.error('[bedrijven] sendMail falló:', e)
  }
}

async function aSysteme(d: Record<string, string>) {
  const apiKey = leerEnv('SYSTEME_API_KEY')
  if (!apiKey) return
  const ctx = { apiKey, reloj: relojDe(7000) }
  try {
    const [nombre, ...resto] = d.naam.split(/\s+/)
    const c = await crearOBuscarContacto(d.email, nombre || '', resto.join(' '), ctx)
    if (c.id === null) {
      console.error('[bedrijven] systeme.io: sin contacto', c.status, c.error)
      return
    }
    await escribirCampos(c.id, camposDePersona(nombre || '', resto.join(' '), d.telefoon), ctx)
    const tag = await resolverEtiqueta(d.onderwerp === 'dossier' ? 'Bedrijven - dossier' : 'Bedrijven - aanvraag', ctx)
    if (tag.id !== null) await asignarEtiqueta(c.id, tag.id, ctx)
  } catch (e) {
    console.error('[bedrijven] systeme.io falló:', e)
  }
}

function json(data: object, status = 200) {
  return new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json' } })
}

function esc(s: string) {
  return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')
}
