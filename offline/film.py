import sys, os, subprocess
from icons import *

def S(stamp, acc, h, b, fn):
    return dict(kind='scene', stamp=stamp, acc=acc, h=h, b=b, fn=fn)

def C(num, title, sub):
    return dict(kind='chapter', num=num, title=title, sub=sub)

L = lambda f, *a, **k: (lambda ctx, t: f(ctx, t, *a, **k))

STORY = [
    dict(kind='title'),
    S('VORWEG', AMBER, 'Ein Gedankenexperiment',
      'Angenommen, das Internet fällt an einem Dienstag weltweit aus. Nicht für Stunden, sondern endgültig. Strom, Kraftwerke und Geräte funktionieren weiter. Nur verbinden lässt sich nichts mehr.',
      L(m_icon, 'globe', 'x', 'WELTWEIT · ENDGÜLTIG')),
    S('VORWEG', AMBER, 'Wie abhängig sind wir?',
      'Fast alles läuft heute über das Netz: Geld, Telefon, Logistik, Behörden, Medizin und Arbeit. Dieses Szenario begleitet eine Gesellschaft durch die ersten fünf Jahre danach.',
      L(m_spokes, 'NETZ', ['Geld', 'Telefon', 'Logistik', 'Behörden', 'Medizin', 'Arbeit'], 4.0)),

    C(1, 'Die ersten Stunden', 'Tag 0'),
    S('TAG 0 · 03:17', RED, 'Das Netz ist weg.',
      'Mitten in der Nacht bricht jede Verbindung ab. Die Router blinken rot. Die meisten Menschen schlafen noch und merken nichts.',
      ill_router),
    S('TAG 0 · 03:40', RED, 'Die Nachtschicht merkt es zuerst',
      'In Rechenzentren, Leitstellen und Krankenhäusern fallen Systeme gleichzeitig aus. Techniker suchen den Fehler zuerst bei sich. Erst nach und nach wird klar: Das Problem ist überall.',
      L(m_icon, 'server', '!', 'ALLE SYSTEME GLEICHZEITIG')),
    S('TAG 0 · 06:30', RED, 'Ein Morgen ohne Nachrichten',
      'Das Handy zeigt keine neuen Nachrichten, die Wetter-App lädt nicht, das Navi findet keine Route. Viele halten es für eine Störung ihres Anbieters und starten das Gerät neu.',
      m_apps),
    S('TAG 0 · 08:30', RED, 'Bezahlen? Nur noch bar.',
      'Kartenzahlung, Online-Banking und viele Geldautomaten fallen aus. Vor den wenigen, die noch Geld ausgeben, bilden sich Schlangen.',
      ill_payment),
    S('TAG 0 · 09:00', RED, 'Stillstand im Verkehr',
      'Bahnen stoppen, weil Stellwerke, Fahrpläne und Leitsysteme vernetzt sind. Flugzeuge bleiben am Boden. Pendler stehen ratlos an Bahnsteigen und Haltestellen.',
      L(m_row, [('train', 'x', 'Bahn'), ('plane', 'x', 'Flug'), ('car', '!', 'Auto')])),
    S('TAG 0 · 11:00', RED, 'Büros ohne Arbeit',
      'E-Mail, Cloud, Videokonferenz: alles weg. Wer im Büro sitzt, kann kaum etwas tun. Viele Firmen schicken ihre Leute am Mittag nach Hause.',
      L(m_row, [('laptop', 'x', 'Rechner'), ('cloud', 'x', 'Cloud'), ('letter', 'x', 'E-Mail')])),
    S('TAG 0 · 12:00', RED, 'Hilfe ohne Notruf?',
      'Notrufzentralen bekommen Anrufe nur noch bruchstückhaft. Rettungswagen fahren nach Funk und Zuruf. Feuerwachen werden zu Anlaufstellen für alle, die Hilfe brauchen.',
      L(m_icon, 'siren', '!', 'NOTRUF GESTÖRT')),
    S('TAG 0 · 15:00', AMBER, 'Die Regierung spricht über Radio',
      'Am Nachmittag unterbricht eine Durchsage das Programm. Die Ursache sei unklar, man arbeite an einer Lösung. Bürger sollen ruhig bleiben und keine Vorräte horten.',
      ill_radio),
    S('TAG 0 · 20:00', AMBER, 'Der erste Abend',
      'Keine Serien, keine Chats, kein Scrollen. Menschen sitzen vor dem Fernseher, der nur noch Antennenprogramme zeigt. In vielen Straßen stehen Nachbarn zusammen und reden.',
      L(m_icon, 'house', None, 'DER ERSTE ABEND OFFLINE')),

    C(2, 'Die erste Woche', 'Tag 1 bis 7'),
    S('TAG 1', AMBER, 'Telefonieren geht nicht mehr',
      'Auch Festnetz und Mobilfunk laufen heute über Internettechnik. Ein Teil der Netze hält sich noch einige Stunden, dann bricht er zusammen. Notrufe kommen nur noch unregelmäßig durch.',
      L(m_row, [('phone', 'x', 'Handy'), ('phone_old', 'x', 'Festnetz')])),
    S('TAG 2', AMBER, 'Die Regale leeren sich',
      'Supermärkte bestellen automatisch, gerade so viel wie nötig. Ohne die Systeme kommt kaum Nachschub. Hamsterkäufe erledigen den Rest.',
      ill_shelves),
    S('TAG 2', AMBER, 'Bargeld wird knapp',
      'Wer kein Bargeld zu Hause hat, steht vor einem Problem. Banken öffnen Filialen im Notbetrieb und zahlen begrenzte Beträge aus. Vor den Schaltern bilden sich lange Schlangen.',
      m_queue),
    S('TAG 3', AMBER, 'Lieferketten reißen',
      'Lkw-Fahrer wissen nicht, wohin. Bestellungen, Frachtpapiere und Routen liefen digital. Die Lager sind voll, aber niemand weiß, was wo gebraucht wird.',
      L(m_icon, 'truck', '?', 'ZIEL UNBEKANNT')),
    S('TAG 3', AMBER, 'Tankstellen unter Druck',
      'Viele Tankstellen schließen, weil Kassen und Nachschub fehlen. Andere verkaufen nur noch gegen bar und begrenzen die Menge pro Auto.',
      L(m_icon, 'fuel', '!', 'MAX. 20 LITER, NUR BAR')),
    S('TAG 4', AMBER, 'Krankenhäuser im Notbetrieb',
      'Patientenakten, Laborwerte und Bestellungen waren digital. Ärzte arbeiten mit Papier und Erinnerung. Planbare Operationen werden abgesagt, Notfälle haben Vorrang.',
      L(m_icon, 'hospital', '!', 'NOTBETRIEB')),
    S('TAG 5', TEAL, 'Wasser und Strom halten',
      'Wasserwerke und Kraftwerke laufen weitgehend weiter. Doch ihre Abstimmung wird schwieriger. In manchen Regionen kommt es zu kurzen Stromausfällen.',
      L(m_row, [('drop', 'ok', 'Wasser'), ('bolt', '!', 'Strom'), ('hospital', '!', 'Kliniken')])),
    S('TAG 5', TEAL, 'Erste Nachbarschaftshilfe',
      'Spontan entstehen Hilfsnetze. Wer einen Gasgrill hat, kocht für die Straße. Wer ein Funkgerät hat, gibt Nachrichten weiter. An jeder Ecke hängen Zettel und Aushänge.',
      L(m_gather, ('Straße', 'Hof', 'Gemeindehaus'))),
    S('TAG 6', AMBER, 'Gerüchte statt Fakten',
      'Ohne Netz verbreiten sich Nachrichten von Mund zu Mund. Ein Angriff? Ein Sonnensturm? Jeder hat eine Theorie. Aushänge am Rathaus werden zur wichtigsten Quelle.',
      m_rumors),
    S('TAG 7', RED, 'Es ist kein Ausfall',
      'Die Regierung bestätigt: Eine Rückkehr des Internets ist nicht absehbar. Zum ersten Mal wird vielen klar, dass dies keine Störung ist, sondern ein Ende.',
      m_calendar),

    C(3, 'Der erste Monat', 'Woche 2 bis 4'),
    S('WOCHE 2', AMBER, 'Notstand und Bezugsscheine',
      'Der Staat rationiert. Behörden arbeiten wieder mit Papier, Boten und Stempeln. Krankenhäuser und Wasserwerke haben Vorrang bei Treibstoff und Material.',
      ill_ration),
    S('WOCHE 2', AMBER, 'Die Rückkehr des Papiers',
      'Formulare, Akten, Karteikarten. Ämter holen alte Schreibmaschinen und Stempel aus den Kellern. Ein Antrag dauert jetzt Wochen statt Minuten.',
      L(m_pair, 'laptop', 'document', 'Online-Antrag', 'Formular')),
    S('WOCHE 3', AMBER, 'Boten und Briefe',
      'Die Post wird wieder zum wichtigsten Kommunikationsweg. Firmen und Ämter setzen eigene Kuriere ein. Ein Brief quer durchs Land braucht mehrere Tage.',
      L(m_pair, 'phone', 'letter', 'Messenger', 'Brief')),
    S('WOCHE 3', AMBER, 'Navigation wie früher',
      'Ohne Kartendienste und Verkehrsdaten nützt das Navi kaum noch etwas. Gedruckte Straßenkarten und Stadtpläne sind innerhalb weniger Tage ausverkauft.',
      L(m_pair, 'pin', 'map', 'Karten-App', 'Straßenkarte')),
    S('WOCHE 3', TEAL, 'Funkamateure werden wichtig',
      'Sie gehören zu den wenigen, die über weite Strecken kommunizieren können. Sie leiten Nachrichten von Stadt zu Stadt weiter. Behörden bitten sie offiziell um Hilfe.',
      m_relay),
    S('WOCHE 4', AMBER, 'Lebensmittel werden verteilt',
      'Supermärkte bekommen Lieferungen nach festen Plänen. Bauern verkaufen direkt ab Hof. In Städten verteilen Freiwillige an Ausgabestellen Grundnahrungsmittel.',
      L(m_row, [('wheat', 'ok', 'Hofladen'), ('truck', '!', 'Lieferplan'), ('basket', 'ok', 'Ausgabe')])),
    S('WOCHE 4', AMBER, 'Schulen ohne Tablets',
      'Schulen öffnen wieder, aber Lernplattformen und Tablets sind nutzlos. Lehrkräfte schreiben an die Tafel. Schulbücher aus alten Beständen kommen zurück in die Klassen.',
      L(m_icon, 'board', 'ok', 'KREIDE STATT CLOUD')),
    S('MONAT 1', AMBER, 'Sicherheit und Ordnung',
      'Polizei und Feuerwehr funken analog. Streifen fahren sichtbar durch die Viertel. In manchen Gegenden organisieren Anwohner zusätzlich eigene Nachtwachen.',
      L(m_icon, 'shield', None, 'PRÄSENZ STATT DATEN')),
    S('MONAT 1', RED, 'Die Börsen bleiben zu',
      'Ohne vernetzten Handel lassen sich Aktien nicht mehr handeln. Vermögen sind eingefroren. Niemand weiß, was Unternehmen ohne Internet noch wert sind.',
      L(m_icon, 'chartlock', 'x', 'HANDEL AUSGESETZT')),

    C(4, 'Die ersten Monate', 'Monat 2 bis 6'),
    S('MONAT 3', RED, 'Die Wirtschaft stürzt ab',
      'Onlinehandel, Plattformen, IT-Dienste: Ganze Branchen verschwinden. Millionen Menschen verlieren ihre Arbeit. Es ist der tiefste Einbruch seit Generationen.',
      ill_chart),
    S('MONAT 3', RED, 'Wer jetzt verliert',
      'IT-Firmen, Onlinehändler, Callcenter, Werbeagenturen und Streamingdienste haben über Nacht kein Geschäftsmodell mehr. Ihre Beschäftigten suchen neue Arbeit.',
      L(m_bars, 'Beschäftigung je Branche (fiktiv)',
        [('IT & Software', -85), ('Onlinehandel', -90), ('Medien & Werbung', -60), ('Banken', -45), ('Industrie', -35)], RED)),
    S('MONAT 4', TEAL, 'Wer jetzt gebraucht wird',
      'Gefragt ist, wer mit den Händen arbeitet oder analoge Abläufe kennt: Handwerker, Landwirte, Buchhalter mit Papierakten, Funker, Fahrer und Lehrkräfte.',
      L(m_bars, 'Nachfrage nach Arbeitskräften (fiktiv)',
        [('Handwerk', 70), ('Landwirtschaft', 60), ('Post & Kuriere', 80), ('Verwaltung', 45), ('Funk & Technik', 65)], TEAL)),
    S('MONAT 4', TEAL, 'Ältere als Lehrmeister',
      'Wer vor 1990 gearbeitet hat, kennt Karteikarten, Rechenschieber und Telefonbücher. Rentner geben Kurse in Buchführung, Kartenlesen und Briefeschreiben.',
      L(m_generations, 'Erfahrung', 'Neugier', ('book', 'letter', 'map'))),
    S('MONAT 5', TEAL, 'Das Comeback der Zeitung',
      'Gedruckte Zeitungen erreichen Auflagen wie seit Jahrzehnten nicht mehr. Kioske sind morgens leer gekauft. Lokale Blätter erleben eine Blütezeit.',
      L(m_icon, 'newspaper', 'up', 'AUSVERKAUFT AB 7 UHR')),
    S('MONAT 5', RED, 'Der Welthandel schrumpft',
      'Bestellungen, Zahlungen und Zollabwicklung liefen digital. Viele internationale Verbindungen brechen ab. Länder spüren das besonders bei Medikamenten und Elektronik.',
      m_globe_routes),
    S('MONAT 6', AMBER, 'Ersatzteile werden Gold',
      'Chips, Smartphones und Computer werden kaum noch gebaut, weil die Lieferketten weltweit verteilt waren. Wer funktionierende Geräte hat, lässt sie reparieren.',
      L(m_row, [('chip', 'x', 'Neue Chips'), ('wrench', 'up', 'Reparatur')])),
    S('MONAT 6', AMBER, 'Geld auf Papier',
      'Kontostände existieren noch in den Rechnern der Banken, aber Überweisungen dauern Tage. Schecks und Überweisungsträger aus Papier kehren zurück.',
      L(m_pair, 'phone', 'cheque', 'Banking-App', 'Scheck')),
    S('MONAT 6', RED, 'Die Preise steigen',
      'Viele Waren sind knapp, Bargeld ist begrenzt. Die Preise klettern schnell. In manchen Regionen wird wieder getauscht: Eier gegen Reparaturen, Holz gegen Arbeitsstunden.',
      L(m_line, 'Preisniveau (fiktiv)', [100, 100, 103, 109, 118, 127, 138, 146, 151, 155], AMBER, 1, 'Tag 0', 'Monat 6')),

    C(5, 'Das erste Jahr', 'Eine neue Normalität'),
    S('JAHR 1', TEAL, 'Die Welt wird kleiner',
      'Handel wird regional. Markt, Verein und Nachbarschaft ersetzen Lieferdienst und Gruppenchat. Wer noch weiß, wie es analog geht, ist gefragt.',
      ill_local),
    S('JAHR 1', TEAL, 'Alte Berufe kehren zurück',
      'Telefonisten, Archivare, Kuriere, Schreibkräfte: Berufe, die fast verschwunden waren, sind wieder gefragt. Umschulungen dauern Wochen, nicht Jahre.',
      L(m_row, [('phone_old', 'up', 'Vermittlung'), ('book', 'up', 'Archiv'), ('bike', 'up', 'Kurier')])),
    S('JAHR 1', TEAL, 'Das Telefon kehrt zurück',
      'Ingenieure bauen alte Vermittlungstechnik wieder auf. Zuerst bekommen Behörden, Kliniken und Firmen Leitungen, später Haushalte. Ein Anruf ist wieder etwas Besonderes.',
      L(m_icon, 'phone_old', 'ok', 'ERST BEHÖRDEN, DANN HAUSHALTE')),
    S('JAHR 1', TEAL, 'Gemeinschaft statt Feed',
      'Vereine, Gemeindehäuser, Stammtische und Nachbarschaftstreffen füllen sich. Viele Menschen kennen mehr Leute persönlich als je zuvor.',
      m_gather),
    S('JAHR 1', RED, 'Einsamkeit auf Distanz',
      'Wer Familie im Ausland hat, verliert den täglichen Kontakt. Briefe brauchen Wochen, Auslandsgespräche sind teuer und selten. Viele Fernbeziehungen zerbrechen.',
      m_distance),
    S('JAHR 1', AMBER, 'Landwirtschaft im Wandel',
      'Moderne Traktoren und Melkroboter brauchten Software-Updates und Ersatzteile aus aller Welt. Höfe greifen auf ältere Maschinen zurück. Die Erträge sinken, aber sie reichen.',
      L(m_row, [('chip', 'x', 'Hightech'), ('wheat', 'ok', 'Ernte')])),
    S('JAHR 1', AMBER, 'Versorgung auf Papier',
      'Kliniken haben sich auf Papier umgestellt. Doch Medikamente aus dem Ausland fehlen, und Spezialwissen ist schwer abzurufen. Die Versorgung ist schlechter als vorher, aber stabil.',
      L(m_icon, 'hospital', '!', 'STABIL, ABER SCHLECHTER')),
    S('JAHR 1', TEAL, 'Bibliotheken als Wissensspeicher',
      'Lexika und Fachbücher sind begehrt wie nie. Bibliotheken verlängern ihre Öffnungszeiten. Universitäten tauschen Forschung per Post und auf Konferenzen aus.',
      L(m_icon, 'book', 'up', 'WISSEN STEHT WIEDER IM REGAL')),

    C(6, 'Die Jahre danach', 'Jahr 2 bis 5'),
    S('JAHR 2', TEAL, 'Die neue Wirtschaft',
      'Die Wirtschaft stabilisiert sich auf niedrigerem Niveau. Produziert wird näher am Verbraucher. Vieles ist teurer und langsamer, aber verlässlicher.',
      L(m_line, 'Wirtschaftsleistung (fiktiv)', [100, 58, 46, 44, 48, 53, 58, 62, 65, 67], TEAL, 0, 'Tag 0', 'Jahr 2', 110)),
    S('JAHR 2', TEAL, 'Neue Mobilität',
      'Weil Ersatzteile und Treibstoff knapp sind, fahren weniger Autos. Fahrräder, Bahnen mit analoger Signaltechnik und Fahrgemeinschaften prägen den Alltag.',
      L(m_row, [('bike', 'up', 'Fahrrad'), ('train', 'ok', 'Bahn'), ('car', 'down', 'Auto')])),
    S('JAHR 3', AMBER, 'Wer kontrolliert die Information?',
      'Wenige Sender und Zeitungen bestimmen, was alle erfahren. Fake News verbreiten sich langsamer, Gegenstimmen aber auch.',
      ill_broadcast),
    S('JAHR 3', AMBER, 'Demokratie ohne Netz',
      'Gewählt wird weiter auf Papier, wie schon vorher. Doch Debatten finden wieder in Sälen, Zeitungen und im Rundfunk statt. Wer dort keinen Zugang hat, wird kaum gehört.',
      L(m_icon, 'ballot', None, 'DEBATTE IM SAAL STATT IM FEED')),
    S('JAHR 3', AMBER, 'Forschung wird langsamer',
      'Ohne weltweiten Austausch arbeiten Forschende isolierter. Ergebnisse verbreiten sich über Fachzeitschriften und Konferenzen, mit Monaten Verzögerung.',
      L(m_distance, 'Monate')),
    S('JAHR 3', TEAL, 'Kultur wird wieder live',
      'Konzerte, Theater, Kino und Lesungen erleben einen Aufschwung. Musik wird wieder auf Platten, Kassetten und CDs gekauft. Lokale Bands füllen die Kneipen.',
      L(m_icon, 'music', 'up', 'LIVE STATT STREAM')),
    S('JAHR 4', TEAL, 'Eine Generation ohne Bildschirm',
      'Kinder, die nach dem Ausfall geboren werden, kennen das Internet nur aus Erzählungen. Für sie ist ein Brief normal und ein Videoanruf so fern wie für uns ein Telegramm.',
      L(m_generations, 'Erinnerung', 'Neue Normalität', ('letter', 'radio', 'book'))),
    S('JAHR 4', AMBER, 'Gewinner und Verlierer',
      'Ländliche Regionen mit Landwirtschaft und Handwerk kommen besser durch als Metropolen, die von Dienstleistung und Daten lebten. Die Landkarte des Wohlstands verschiebt sich.',
      L(m_bars, 'Wohlstand gegenüber vorher (fiktiv)',
        [('Ländliche Regionen', -15), ('Kleinstädte', -25), ('Industriestädte', -35), ('Metropolen', -55)], AMBER)),
    S('JAHR 5', TEAL, 'Wie geht es den Menschen?',
      'Viele spüren weniger Druck durch ständige Erreichbarkeit. Andere vermissen Wissen, Unterhaltung und Kontakte auf Knopfdruck. Die Gesellschaft ist langsamer geworden, im Guten wie im Schlechten.',
      L(m_icon, 'heart', None, 'LANGSAMER')),

    C(7, 'Epilog', 'Was bleibt'),
    S('JAHR 5', TEAL, 'Und dann?',
      'Das Internet ist im Kern eine Idee: Computer verbinden. Irgendwo wird schon das erste neue Netz gebaut. Kleiner, nationaler, kontrollierter.',
      ill_newnet),
    S('FAZIT', AMBER, 'Was bleibt',
      'Ein Leben ohne Internet ist möglich. Aber der Übergang wäre hart, teuer und für viele gefährlich. Am stärksten träfe er die, die am meisten auf vernetzte Systeme angewiesen sind.',
      L(m_icon, 'globe', 'ok', 'MÖGLICH, ABER HART')),
    S('FRAGE', TEAL, 'Und du?',
      'Wie lange kämst du ohne Netz aus? Hast du etwas Bargeld, wichtige Nummern auf Papier und ein Radio mit Batterien?',
      L(m_row, [('cash', 'ok', 'Bargeld'), ('notebook', 'ok', 'Nummern'), ('radio', 'ok', 'Radio')])),
    dict(kind='end'),
]

def duration(sc):
    k = sc['kind']
    if k == 'title': return 6.0
    if k == 'end': return 7.0
    if k == 'chapter': return 6.0
    words = len(sc['b'].split()) + len(sc['h'].split())
    return round(max(11.0, 5.0 + words / 2.4), 2)

for sc in STORY: sc['dur'] = duration(sc)
STARTS = []
_acc = 0
for sc in STORY:
    STARTS.append(_acc); _acc += sc['dur']
TOTAL = _acc
CH_START = [STARTS[i] for i, sc in enumerate(STORY) if sc['kind'] == 'chapter']
CHAPTER_OF = []
_c = 0; _title = ''
for sc in STORY:
    if sc['kind'] == 'chapter': _c = sc['num']; _title = sc['title']
    CHAPTER_OF.append((_c, _title))

def header(ctx, i, t):
    ch, title = CHAPTER_OF[i]
    lab = 'OFFLINE · EIN SZENARIO' if ch == 0 else f'OFFLINE · KAPITEL {ch} · {title.upper()}'
    text(ctx, lab, 80, 130, 26, DIM, 1, bold=True, spacing=4)
    g = (STARTS[i] + t) / TOTAL
    x0, x1 = 80, 1000
    seg(ctx, x0, 180, x1, 180, '#262d3a', 1, 6)
    seg(ctx, x0, 180, x0 + (x1 - x0) * g, 180, AMBER, 1, 6)
    for cs in CH_START:
        x = x0 + (x1 - x0) * cs / TOTAL
        circle(ctx, x, 180, 7, AMBER if cs <= STARTS[i] + t else '#3a4352')

def draw(ctx, i, t):
    sc = STORY[i]
    ctx.set_source_surface(background()); ctx.paint()
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    k = sc['kind']
    if k == 'title':
        header(ctx, i, t)
        ill_title(ctx, t)
        a = appear(t, 0.3, 0.7)
        text(ctx, 'OFFLINE', 540, 1310 - (1 - a) * 30, 190, '#f2f5f8', a, bold=True, align='center', spacing=6)
        a2 = appear(t, 1.0, 0.7)
        for kk, ln in enumerate(wrap(ctx, 'Was passiert, wenn das Internet für immer ausfällt?', 54, False, 860)):
            text(ctx, ln, 540, 1430 + kk * 72, 54, GRAY, a2, align='center')
        text(ctx, 'Ein Szenario in 7 Kapiteln', 540, 1640, 36, AMBER, appear(t, 1.8, 0.6), bold=True, align='center', spacing=2)
    elif k == 'chapter':
        header(ctx, i, t)
        a = appear(t, 0.2, 0.7)
        text(ctx, f'KAPITEL {sc["num"]}', 540, 820, 44, AMBER, a, bold=True, align='center', spacing=10)
        seg(ctx, 540 - 120 * a, 860, 540 + 120 * a, 860, AMBER, a, 4)
        a2 = appear(t, 0.6, 0.7)
        for kk, ln in enumerate(wrap(ctx, sc['title'], 110, True, 940)):
            text(ctx, ln, 540, 1000 + kk * 125 + (1 - a2) * 30, 110, '#f2f5f8', a2, bold=True, align='center')
        text(ctx, sc['sub'], 540, 1160 + (len(wrap(ctx, sc['title'], 110, True, 940)) - 1) * 125, 46, GRAY,
             appear(t, 1.2, 0.6), align='center')
        big = str(sc['num'])
        text(ctx, big, 540, 640, 300, '#1b2130', appear(t, 0.0, 1.0), bold=True, align='center')
    elif k == 'end':
        a = appear(t, 0.3, 0.8)
        text(ctx, 'OFFLINE', 540, 900, 150, '#f2f5f8', a, bold=True, align='center', spacing=6)
        text(ctx, 'Ein fiktives Szenario.', 540, 1010, 46, GRAY, appear(t, 1.0, 0.7), align='center')
        text(ctx, 'Keine Prognose, sondern ein Gedankenexperiment.', 540, 1075, 38, DIM, appear(t, 1.6, 0.7), align='center')
        text(ctx, 'ENDE', 540, 1300, 40, AMBER, appear(t, 2.4, 0.7), bold=True, align='center', spacing=12)
    else:
        header(ctx, i, t)
        sc['fn'](ctx, t)
        a = appear(t, 0.15, 0.5)
        text(ctx, sc['stamp'], 80 - (1 - a) * 40, 350, 88, sc['acc'], a, bold=True, spacing=2)
        a = appear(t, 0.5, 0.6)
        y = 1265
        hl = wrap(ctx, sc['h'], 74, True, 920)
        for kk, ln in enumerate(hl):
            text(ctx, ln, 80, y + kk * 86 + (1 - a) * 25, 74, '#f2f5f8', a, bold=True)
        y += (len(hl) - 1) * 86 + 78
        a = appear(t, 1.2, 0.7)
        bl = wrap(ctx, sc['b'], 41, False, 920)
        for kk, ln in enumerate(bl):
            text(ctx, ln, 80, y + kk * 57 + (1 - a) * 20, 41, GRAY, a)
    text(ctx, 'Fiktives Szenario, keine Prognose', 540, 1870, 26, DIM, 0.8, align='center')
    fade = min(clamp(t / 0.4), clamp((sc['dur'] - t) / 0.45))
    if fade < 1:
        ctx.set_source_rgba(0, 0, 0, 1 - ease(fade)); ctx.paint()

def still(i, t, path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    draw(cairo.Context(s), i, t); s.write_to_png(path)

def render_scene(i, outdir):
    sc = STORY[i]
    tmp = os.path.join(outdir, f'tmp_{i:03d}.mp4')
    fin = os.path.join(outdir, f'scene_{i:03d}.mp4')
    nf = int(round(sc['dur'] * FPS))
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '22',
                          '-preset', 'veryfast', '-threads', '1', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp],
                         stdin=subprocess.PIPE)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(s)
    for f in range(nf):
        draw(ctx, i, f / FPS); s.flush()
        p.stdin.write(bytes(s.get_data()))
    p.stdin.close()
    if p.wait() != 0: raise SystemExit(f'scene {i} failed')
    os.replace(tmp, fin)

if __name__ == '__main__':
    mode, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    if mode == 'info':
        print('scenes', len(STORY), 'total', round(TOTAL, 1), 's =', round(TOTAL / 60, 2), 'min')
        for i, sc in enumerate(STORY):
            if sc['kind'] == 'scene':
                print(i, sc['dur'], sc['stamp'], sc['h'])
    elif mode == 'stills':
        for spec in sys.argv[3:]:
            i, t = spec.split('@'); still(int(i), float(t), os.path.join(out, f's{int(i):03d}_{t}.png'))
    elif mode == 'render':
        k, n = int(sys.argv[3]), int(sys.argv[4])
        for i in range(len(STORY)):
            if i % n == k and not os.path.exists(os.path.join(out, f'scene_{i:03d}.mp4')):
                render_scene(i, out); print('done', i, flush=True)
