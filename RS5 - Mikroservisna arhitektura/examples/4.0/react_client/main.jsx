import React, { useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'
import './style.css'

const eur = new Intl.NumberFormat('hr-HR', { style: 'currency', currency: 'EUR' })
const servisi = [
  { naziv: 'Katalog', port: 8080, ruta: '/proizvodi' },
  { naziv: 'Naručivanje', port: 8081, ruta: '/narudzbe' },
  { naziv: 'Plaćanje', port: 8082, ruta: '/placanja' },
]

const fotografije = {
  7: { src: '/tipkovnica.webp', izvor: 'https://unsplash.com/photos/pgK2Khi85dU' },
  8: { src: '/mis.webp', izvor: 'https://unsplash.com/photos/O5CZSXxT8NE' },
  9: { src: '/monitor.webp', izvor: 'https://unsplash.com/photos/BBgkm62ySL0' },
  10: { src: '/laptop.webp', izvor: 'https://unsplash.com/photos/Hin-rzhOdWs' },
}

function Kartica({ proizvod, zauzeto, naruci }) {
  const [kolicina, postaviKolicinu] = useState(1)
  const slika = fotografije[proizvod.id]
  const qtyId = 'qty-' + proizvod.id
  return (
      <article className="product">
        {slika && <a className="foto-link" href={slika.izvor} aria-label={'Fotografija na Unsplashu: ' + proizvod.naziv}><img className="photo" src={slika.src} alt={proizvod.naziv} /></a>}
        <div className="details">
          <small>Katalog / Proizvod #{proizvod.id}</small>
          <h2>{proizvod.naziv}</h2>
          <p className="price">{eur.format(proizvod.cijena_eur)}</p>
          <label htmlFor={qtyId}>Količina</label>
          <div className="stepper">
            <button aria-label="Smanji količinu" disabled={kolicina <= 1 || zauzeto} onClick={() => postaviKolicinu(kolicina - 1)}>−</button>
            <output id={qtyId}>{kolicina}</output>
            <button aria-label="Povećaj količinu" disabled={kolicina >= 1000 || zauzeto} onClick={() => postaviKolicinu(kolicina + 1)}>+</button>
          </div>
          <div className="total"><span>Ukupno</span><strong>{eur.format(kolicina * proizvod.cijena_eur)}</strong></div>
          <button className="buy" disabled={zauzeto} onClick={() => naruci(proizvod.id, kolicina)}>Naruči <span aria-hidden="true">→</span></button>
        </div>
      </article>
  )
}

function Webshop() {
  const [proizvodi, postaviProizvode] = useState([])
  const [narudzba, postaviNarudzbu] = useState(null)
  const [placanje, postaviPlacanje] = useState(null)
  const [pozivi, postaviPozive] = useState([])
  const [greska, postaviGresku] = useState('')
  const [zauzeto, postaviZauzeto] = useState(true)

  async function poziv(putanja, podaci) {
    const metoda = podaci ? 'POST' : 'GET'
    let status = 'Bez odgovora'
    try {
      const odgovor = await fetch(putanja, podaci && {
        method: metoda, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(podaci),
      })
      status = odgovor.status
      if (!odgovor.ok) {
        const opis = await odgovor.text()
        throw new Error(opis || 'Servis nije dostupan.')
      }
      return await odgovor.json()
    } finally {
      postaviPozive(stari => [{ metoda, putanja, status }, ...stari].slice(0, 20))
    }
  }

  async function izvrsi(radnja) {
    postaviZauzeto(true)
    postaviGresku('')
    try { await radnja() }
    catch (e) { postaviGresku(e.message) }
    finally { postaviZauzeto(false) }
  }

  function ucitajKatalog() {
    return izvrsi(async () => postaviProizvode(await poziv('/proizvodi')))
  }

  useEffect(() => { ucitajKatalog() }, [])

  async function provjeriPlacanje(id) {
    postaviPlacanje(await poziv('/placanja/' + id))
  }

  function naruci(proizvodId, kolicina) {
    izvrsi(async () => {
      const nova = await poziv('/narudzbe', { proizvod_id: proizvodId, kolicina })
      postaviNarudzbu(nova)
      postaviPlacanje(null)
      if (nova.placanje_id) await provjeriPlacanje(nova.placanje_id)
    })
  }

  return <>
    <header><div className="bar"><img className="logo" src="/fipu.png" alt="FIPU – Sveučilište Jurja Dobrile u Puli" />
      <nav><a href="#katalog">Katalog</a><a href="#servisi">Mikroservisi</a></nav></div></header>
    <main>
      <h1>FIPU-webshop<span aria-hidden="true">.</span></h1>
      <section id="katalog" className="catalog" aria-label="Katalog proizvoda">
        {proizvodi.map(proizvod => <Kartica key={proizvod.id} proizvod={proizvod} zauzeto={zauzeto} naruci={naruci} />)}
      </section>
      {greska && <p role="alert" className="error">{greska}</p>}
      {narudzba && <section className="receipt" aria-live="polite">
        <div><small>Zaprimljena narudžba</small><h2>Nr. {narudzba.narudzba_id} · {eur.format(narudzba.ukupno_eur)}</h2></div>
        <div>{narudzba.placanje_id ? <>
          <p>Plaćanje #{narudzba.placanje_id} · {({ placeno: 'Plaćeno', na_cekanju: 'Na čekanju' })[placanje?.status] || 'Status nepoznat'}</p>
          <button disabled={zauzeto} onClick={() => izvrsi(() => provjeriPlacanje(narudzba.placanje_id))}>Provjeri plaćanje</button>
          {placanje?.status === 'na_cekanju' && <button disabled={zauzeto} onClick={() => izvrsi(async () => postaviPlacanje(await poziv('/placanja/' + narudzba.placanje_id + '/potvrdi', {})))}>Potvrdi plaćanje</button>}
        </> : <p>Narudžba je spremljena. Ishod plaćanja nije potvrđen.</p>}</div>
      </section>}
      <section id="servisi"><div className="section-title"><h2>Mikroservisi</h2><button disabled={zauzeto} onClick={ucitajKatalog}>Osvježi katalog</button></div>
        <div className="services">{servisi.map(servis => {
          const zadnji = pozivi.find(p => p.putanja.startsWith(servis.ruta))
          return <div key={servis.port}><strong>{servis.naziv}</strong><code>localhost:{servis.port}</code>
            <small>{zadnji ? 'Zadnji odgovor · ' + zadnji.status : 'Bez poziva iz klijenta'}</small></div>
        })}</div>
        <h3>HTTP pozivi klijenta</h3>
        <ol>{pozivi.map((p, i) => <li key={i}><b>{p.metoda}</b><code>{p.putanja}</code><span>{p.status}</span></li>)}</ol>
      </section>
    </main>
  </>
}

createRoot(document.getElementById('root')).render(<Webshop />)
