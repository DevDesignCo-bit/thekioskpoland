from pathlib import Path
from html import escape as esc
import json
import shutil

site=Path(__file__).resolve().parent
o=json.loads((site/'offer.json').read_text(encoding='utf-8'))
def v(key): return esc(o[key])
email=f'<a href="mailto:{v("support_email")}">{v("support_email")}</a>'
price=f'{v("price_including_vat")} {v("currency")} (z VAT)'
command=f'{v("keyword")} na {v("shortcode")}'
logo='assets/kiosk-logo.png'
(site/'assets').mkdir(exist_ok=True)
shutil.copy2(site/'templates/legal-base.css',site/'legal.css')
with (site/'legal.css').open('a',encoding='utf-8') as f:
 f.write('''
/* Polish pages reuse the existing The Kiosk help-centre template. */
body{background:#fff}.legal-page{width:min(100%,1100px)}
.legal-brand img{width:207px;height:53px;object-fit:contain}.legal-layout{gap:48px}.content{min-width:0}.content a{overflow-wrap:anywhere}
.provider-details{margin:18px 0 26px}.provider-details dt{font-weight:700;margin-top:12px;font-size:13px}.provider-details dd{margin:3px 0 0;font-size:14px;line-height:1.6;overflow-wrap:anywhere}
.offer-summary{padding:18px;background:#eff9f5;border-radius:10px;margin:20px 0}.offer-summary p{margin:5px 0}
.document-actions{display:flex;gap:12px;flex-wrap:wrap;margin:22px 0}.document-actions a,.document-actions button{border:0;border-radius:7px;padding:12px 16px;background:#29bd8e;color:#fff;font:700 13px Arial;text-decoration:none;cursor:pointer}
.statement{white-space:pre-wrap;font:14px/1.7 Arial;margin:25px 0;padding:20px;background:#f4f8f7;border-radius:8px;overflow-wrap:anywhere}
a:focus-visible,button:focus-visible{outline:3px solid #26566a;outline-offset:4px}
.legal-footer nav{display:flex;justify-content:center;flex-wrap:wrap;gap:15px}.legal-footer a{margin:0}
@media(max-width:720px){.legal-header{align-items:flex-start;gap:12px}.legal-brand img{width:158px;height:auto}.back{max-width:100px;text-align:right}.provider-details dd,.statement{font-size:13px}.content p,.content li{font-size:13px;line-height:1.65}.legal-footer a{font-size:11px}}
@media print{.side,.legal-footer,.back,.document-actions{display:none}.legal-page{width:100%;padding:0}.legal-layout{display:block;padding:20px 0}.content{max-width:none}body{background:white}.statement{background:white;padding:0}}
''')

links=[('contact.html','Kontakt'),('terms.html','Zasady i warunki'),('imprint.html','Informacje prawne'),('publisher.html','Wydawca')]
def nav(active=None):
 return ''.join(f'<a href="{url}"'+(' class="active" aria-current="page"' if url==active else '')+f'>{label}</a>' for url,label in links)
def footer():
 return f'<footer class="landing-footer"><nav aria-label="Informacje i pomoc">{nav()}</nav><p class="copyright">&copy; The Kiosk. Wszelkie prawa zastrzeżone.</p></footer>'
def head(title,css):
 return f'''<!doctype html>
<html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#29bd8e"><meta name="robots" content="noindex, nofollow"><title>{esc(title)} | The Kiosk</title><link rel="icon" type="image/png" href="{logo}"><link rel="stylesheet" href="{css}"></head>'''
def write(name,title,body):
 html=head(title,'legal.css')+f'''<body><main class="legal-page"><header class="legal-header"><a class="legal-brand" href="index.html"><img src="assets/kiosk-logo-full.png" alt="The Kiosk Magazines" width="207" height="53"></a><a class="back" href="index.html">Wróć do strony głównej</a></header><div class="legal-layout"><aside class="side" aria-label="Centrum pomocy"><h2>CENTRUM POMOCY</h2><nav>{nav(name)}</nav></aside><article class="content"><h1>{esc(title)}</h1>{body}</article></div><footer class="legal-footer"><nav aria-label="Informacje i pomoc">{nav(name)}</nav></footer></main></body></html>'''
 (site/name).write_text(html,encoding='utf-8')
def company():
 fields=[('Dostawca usługi',v('provider_name')),('Forma prawna','SAS – société par actions simplifiée, spółka prawa francuskiego'),('Siedziba i adres korespondencyjny',v('provider_address')),('Rejestr przedsiębiorców',v('company_register')),('SIREN',v('siren')),('SIRET',v('siret')),('Numer VAT UE',v('vat_number')),('Kapitał zakładowy',v('share_capital')),('Prezes',v('president')),('E-mail',email),('Telefon kontaktowy',v('support_phone'))]
 return '<dl class="provider-details">'+''.join(f'<dt>{k}</dt><dd>{val}</dd>' for k,val in fields)+'</dl>'
summary=f'<div class="offer-summary"><p>Cena: {price} za jeden SMS Premium.</p><p>Okres dostępu: {v("access_period")}.</p><p>Treść SMS: {v("keyword")}. Numer: {v("shortcode")}.</p><p>Zakup jednorazowy. Bez subskrypcji i automatycznego odnowienia.</p></div>'

landing=head('Cyfrowe gazety i czasopisma','styles.css')+f'''<body><div class="landing"><main class="landing-main"><div class="hero"><img src="assets/hero.png" width="404" height="402" alt="Cyfrowe czasopisma i symbol dostępu przez SMS" fetchpriority="high"><a class="home-link" href="index.html" aria-label="The Kiosk – strona główna"></a></div><section class="offer" aria-labelledby="offer-title"><h1 class="headline" id="offer-title">Nielimitowany dostęp do ponad<br>130 gazet i czasopism</h1><a class="cta" href="{v('cta_url')}">DOŁĄCZ</a><p class="price">Zakup jednorazowy: {price}</p><p class="access">Okres dostępu: {v('access_period')}</p><section class="sms-box" id="sms-instructions" tabindex="-1" aria-labelledby="sms-title"><h2 id="sms-title">Uzyskaj dostęp przez SMS!</h2><p class="sms-command"><strong>{v('keyword')}</strong> na <strong>{v('shortcode')}</strong></p><p class="sms-cost">{price} / SMS</p><p class="sms-model">Zakup jednorazowy · Dostęp: {v('access_period')}</p><p class="sms-provider">{v('provider_name')}</p></section><p class="sms-help">Wpisz treść SMS i wyślij ją na podany numer. Wysłanie SMS Premium jest płatne. Samo otwarcie tej strony nie powoduje naliczenia opłaty.</p></section><div class="legal-copy"><p>The Kiosk umożliwia dostęp do cyfrowych gazet i czasopism o różnorodnej tematyce. Przeglądaj katalog i czytaj dostępne publikacje.</p><p>Jest to zakup jednorazowy za {price}, dokonywany przez wysłanie SMS Premium o treści {v('keyword')} na numer {v('shortcode')}. Okres dostępu: {v('access_period')}. Opłata zostanie doliczona do rachunku za telefon komórkowy lub pobrana z salda prepaid. Usługa nie jest subskrypcją i nie odnawia się automatycznie. Koszty transmisji danych zależą od taryfy operatora.</p><p>Przed zakupem zapoznaj się z <a href="terms.html">Regulaminem</a>, w tym z zasadami <a href="withdrawal.html">odstąpienia od umowy</a> i <a href="terms.html#reklamacje">reklamacji</a>. Osoba dokonująca zakupu musi być uprawniona do korzystania z numeru i ponoszenia opłat lub posiadać zgodę osoby odpowiedzialnej za rachunek.</p><p>Dostawca: {v('provider_name')}, {v('provider_address')}. Kontakt: {email}. Pełne dane dostawcy: <a href="imprint.html">Informacje prawne</a>.</p></div></main>{footer()}</div></body></html>'''
(site/'index.html').write_text(landing,encoding='utf-8')

withdrawal=f'''<p>Konsument może odstąpić od umowy zawartej na odległość w ciągu 14 dni od dnia jej zawarcia, bez podawania przyczyny, z zastrzeżeniem ustawowych wyjątków opisanych poniżej.</p><p>Wyślij jednoznaczne oświadczenie na adres {email} albo pocztą: {v('provider_name')}, {v('provider_address')}. Wystarczy wysłać oświadczenie przed upływem terminu. Skorzystanie z formularza jest dobrowolne.</p><p>W przypadku płatnych treści cyfrowych niedostarczanych na nośniku materialnym utrata prawa odstąpienia wymaga uprzedniej wyraźnej zgody na rozpoczęcie dostarczania przed upływem terminu, przyjęcia do wiadomości utraty tego prawa i otrzymania potwierdzenia zawarcia umowy na trwałym nośniku. Sam zakup lub skorzystanie z dostępu nie zastępuje tych warunków.</p><p>Po skutecznym odstąpieniu zwrot należnych płatności nastąpi niezwłocznie, najpóźniej w ciągu 14 dni od otrzymania oświadczenia, tą samą metodą płatności, chyba że konsument zgodzi się na inną bezpłatną metodę. Prawo do reklamacji pozostaje niezależne od prawa odstąpienia.</p>'''

terms=f'''<p class="updated">Wersja: {v('version_date')}</p><p>Regulamin dotyczy jednorazowej usługi The Kiosk oferowanej konsumentom w Polsce i opłacanej przez SMS Premium.</p>
<h2>1. Dostawca i kontakt</h2><p>Stroną umowy o dostęp do The Kiosk oraz dostawcą dodatkowego świadczenia jest {v('provider_name')}. Reklamacje dotyczące treści i dostępu należy kierować do tego podmiotu.</p>{company()}
<h2>2. Przedmiot usługi</h2><p>The Kiosk udostępnia katalog ponad 130 cyfrowych gazet i czasopism o różnorodnej tematyce. Zakup zapewnia osobisty, niewyłączny i nieprzenoszalny dostęp do dostępnych publikacji przez wskazany okres. Podgląd okładek ma charakter prezentacyjny; dostępne tytuły i wydania są widoczne w katalogu.</p>
<h2>3. Cena, okres dostępu i model płatności</h2>{summary}<p>Nie ma opłat cyklicznych. Dostęp wygasa po upływie zakupionego okresu i nie przedłuża się automatycznie. Każdy kolejny zakup wymaga nowego, świadomego zamówienia. Nie trzeba wysyłać SMS STOP ani anulować subskrypcji.</p><p>Opłatę za SMS Premium rozlicza operator komórkowy na rachunku abonenta albo pobiera z salda prepaid. Numer musi mieć możliwość korzystania z usług Premium i odpowiednie środki lub limit. Korzystanie z internetu może powodować odrębne opłaty według taryfy operatora.</p>
<h2>4. Zamówienie i otrzymanie dostępu</h2><p>Przed złożeniem zamówienia użytkownik zapoznaje się z opisem usługi, łączną ceną, okresem dostępu i Regulaminem. Zamówienie składa przez ręczne wysłanie SMS o treści {v('keyword')} na numer {v('shortcode')}. Wysłanie wiadomości oznacza zamówienie z obowiązkiem zapłaty wskazanej ceny. Otwarcie strony nie stanowi płatnego zamówienia. Przycisk DOŁĄCZ prowadzi do dalszego etapu obsługi pod adresem https://tkiosk.co/Rkab; zasady płatnego zamówienia pozostają takie, jak wskazano powyżej.</p><p>Po obsłużeniu prawidłowego zamówienia użytkownik otrzymuje SMS z instrukcją dostępu. Potwierdzenie umowy powinno obejmować warunki zakupu na trwałym nośniku. Okres dostępu liczony jest od udostępnienia dostępu. W razie braku wiadomości lub problemu z dostępem należy skontaktować się z obsługą klienta. Użytkownik musi być uprawniony do rozporządzania numerem i ponoszenia opłat albo mieć zgodę osoby odpowiedzialnej za rachunek.</p>
<h2>5. Wymagania techniczne i korzystanie</h2><p>Do odczytu publikacji potrzebne są urządzenie z dostępem do internetu oraz aktualna przeglądarka obsługująca HTML5 i JavaScript. Do zamówienia niezbędny jest polski numer komórkowy obsługujący daną usługę SMS Premium. Dostępność zależy także od ustawień i blokad operatora. Nie należy przesyłać innym osobom otrzymanego kodu lub indywidualnego linku dostępowego.</p>
<h2 id="odstapienie">6. Odstąpienie od umowy</h2>{withdrawal}<p><a href="withdrawal.html">Instrukcja i wzór oświadczenia o odstąpieniu</a>.</p>
<h2 id="reklamacje">7. Reklamacje i zgodność z umową</h2><p>Reklamację dotyczącą dostępu, treści lub zamówienia można przesłać e-mailem na {email} lub listownie na adres dostawcy. Warto podać numer telefonu użyty do zamówienia, datę i opis problemu, żądanie oraz sposób kontaktu. Brak dokumentu zakupu nie wyklucza zgłoszenia, jeżeli transakcję można ustalić inaczej.</p><p>Dostawca odpowiada konsumentowi w ciągu 14 dni od otrzymania reklamacji na papierze lub innym trwałym nośniku, np. e-mailem. Brak odpowiedzi w tym terminie oznacza uznanie reklamacji, chyba że szczególny przepis przewiduje inaczej.</p><p>W przypadku niedostarczenia treści można zażądać ich dostarczenia. Przy niezgodności treści cyfrowych lub usługi cyfrowej z umową konsument może żądać doprowadzenia do zgodności, a w przypadkach określonych prawem obniżenia ceny lub odstąpienia od umowy. Regulamin nie ogranicza ustawowej odpowiedzialności dostawcy. Zastrzeżenia do rozliczeń operatora można zgłaszać także operatorowi; nie wyłącza to reklamacji do dostawcy.</p>
<h2>8. Własność intelektualna</h2><p>Prawa do publikacji, okładek, znaków i materiałów należą do ich uprawnionych właścicieli. Dostęp służy prywatnemu, niekomercyjnemu korzystaniu. Nie daje prawa do rozpowszechniania publikacji ani udostępniania kodów osobom trzecim, z zachowaniem dozwolonego użytku wynikającego z prawa.</p>
<h2>9. Prawo właściwe i rozstrzyganie sporów</h2><p>Do umów z konsumentami zamieszkałymi w Polsce stosuje się prawo polskie. Żadne postanowienie Regulaminu nie pozbawia konsumenta bezwzględnie obowiązującej ochrony.</p><p>Spory rozpoznają sądy właściwe według obowiązujących przepisów. Konsument może dochodzić roszczeń przed właściwym sądem w Polsce, w tym sądem swojego miejsca zamieszkania, gdy przepisy to przewidują. Regulamin nie ustanawia wyłącznej właściwości sądów francuskich.</p><p>Pomoc można uzyskać u miejskiego lub powiatowego rzecznika konsumentów albo w <a href="https://konsument.gov.pl/">Europejskim Centrum Konsumenckim</a>. Informacje o pozasądowych sposobach rozwiązywania sporów: <a href="https://polubowne.uokik.gov.pl/">UOKiK</a>. Skorzystanie z pomocy nie odbiera prawa do sądu.</p>
<h2>10. Wersja Regulaminu i dokumenty</h2><p>Do zakupu stosuje się cenę, okres dostępu i Regulamin przedstawione przy składaniu danego zamówienia. Zmiany dotyczące przyszłych ofert nie zmieniają już zawartej umowy.</p><p>Informacje o ochronie danych osobowych znajdują się w <a href="privacy.html">Polityce prywatności</a>.</p><div class="document-actions"><a href="regulamin.txt" download>Pobierz Regulamin</a><a href="withdrawal.html">Formularz odstąpienia</a></div>'''
write('terms.html','Zasady i warunki',terms)

write('contact.html','Kontakt',f'''<p>Masz pytanie dotyczące The Kiosk, opłaty SMS Premium lub dostępu do publikacji? Skontaktuj się z obsługą klienta.</p><h2>Obsługa klienta i reklamacje</h2><p>E-mail: {email}</p><p>Telefon: {v('support_phone')}</p><p>Adres korespondencyjny: {v('provider_name')}, {v('provider_address')}.</p><p>W zgłoszeniu warto podać numer telefonu, z którego wysłano SMS, datę zakupu i opis problemu. Nie przesyłaj haseł ani danych karty płatniczej.</p><div class="document-actions"><a href="mailto:{v('support_email')}">Napisz do nas</a></div><p><a href="terms.html#reklamacje">Procedura reklamacyjna</a> · <a href="withdrawal.html">Odstąpienie od umowy</a> · <a href="privacy.html">Polityka prywatności</a></p><h2>Twoja oferta</h2>{summary}''')
write('imprint.html','Informacje prawne',f'''<p>Podmiotem odpowiedzialnym za oferowanie dodatkowego świadczenia The Kiosk konsumentom w Polsce jest:</p>{company()}<p>Warunki zakupu, prawa konsumenta oraz procedurę reklamacji określa <a href="terms.html">Regulamin</a>.</p><p>Informacje o podmiotach realizujących dodatkowe świadczenia są dostępne w <a href="https://bip.uke.gov.pl/rejestr-premium/">rejestrze numerów prowadzonym przez Prezesa UKE</a>.</p><p><a href="privacy.html">Polityka prywatności</a></p>''')
write('publisher.html','Wydawca',f'''<h2>Operator platformy The Kiosk</h2><p>{v('provider_name')} jest dostawcą dostępu do platformy The Kiosk w ramach opisanej oferty dla Polski.</p>{company()}<h2>Publikacje w katalogu</h2><p>Gazety i czasopisma pochodzą od ich wydawców. Nazwy tytułów, okładki i znaki towarowe pozostają własnością odpowiednich podmiotów. Dostawca platformy nie jest automatycznie wydawcą każdej publikacji dostępnej w katalogu.</p><p><a href="{v('content_url')}">Przejdź do The Kiosk</a> · <a href="terms.html">Zasady korzystania</a></p>''')

form=f'''WZÓR FORMULARZA ODSTĄPIENIA OD UMOWY
(Wypełnij i wyślij tylko wtedy, gdy chcesz odstąpić od umowy.)

Adresat: {o['provider_name']}
{o['provider_address']}
E-mail: {o['support_email']}

Niniejszym informuję o odstąpieniu od umowy o dostarczanie treści cyfrowych / świadczenie usługi The Kiosk.

Data zawarcia umowy: ____________________
Numer telefonu użyty do zakupu: ____________________
Imię i nazwisko konsumenta: ____________________
Adres konsumenta: ____________________
Adres e-mail lub inny kontakt do odpowiedzi: ____________________
Data: ____________________
Podpis (tylko przy formularzu papierowym): ____________________

Formularz jest dobrowolny. Do odstąpienia wystarczy jednoznaczne oświadczenie.
'''
(site/'formularz-odstapienia.txt').write_text(form,encoding='utf-8-sig')
write('withdrawal.html','Odstąpienie od umowy',withdrawal+f'<div class="document-actions"><a href="formularz-odstapienia.txt" download>Pobierz formularz</a><button type="button" id="print-document">Drukuj</button></div><pre class="statement">{esc(form)}</pre><script src="documents.js" defer></script>')
(site/'documents.js').write_text("document.querySelector('#print-document')?.addEventListener('click', () => window.print());\n",encoding='utf-8')

write('privacy.html','Polityka prywatności',f'''<h2>Administrator i kontakt</h2><p>Administratorem danych przetwarzanych w celu obsługi opisanej oferty jest {v('provider_name')}, {v('provider_address')}. Kontakt w sprawach danych osobowych: {email}.</p><h2>Dane związane z zakupem i pomocą</h2><p>Do realizacji zamówienia i udostępnienia dostępu wykorzystywane są dane transakcji, numer telefonu, identyfikator dostępu oraz niezbędne dane techniczne. Jeśli kontaktujesz się z obsługą, przetwarzane są dane podane w korespondencji.</p><p>Dane służą wykonaniu umowy, realizacji obowiązków prawnych oraz rozpatrywaniu reklamacji i ochronie roszczeń. Podstawami są odpowiednio art. 6 ust. 1 lit. b, c oraz f RODO. Dane nie są wykorzystywane do marketingu bez odpowiedniej podstawy prawnej.</p><h2>Odbiorcy i przechowywanie</h2><p>W obsłudze zamówienia uczestniczą operator komórkowy, integrator płatności oraz niezbędni dostawcy techniczni i obsługi klienta. Dane są przechowywane przez czas potrzebny do wykonania umowy, rozpatrzenia zgłoszeń oraz okresy wymagane prawem lub uzasadnione dochodzeniem roszczeń.</p><h2>Twoje prawa</h2><p>Możesz wystąpić o dostęp do danych, sprostowanie, usunięcie, ograniczenie przetwarzania i przeniesienie danych oraz wnieść sprzeciw, jeżeli spełnione są przesłanki określone w RODO. Jeżeli przetwarzanie opiera się na zgodzie, można ją wycofać. Przysługuje skarga do <a href="https://uodo.gov.pl/">Prezesa UODO</a>.</p><h2>Ta strona</h2><p>Strona informacyjna nie zawiera formularza zbierającego numer telefonu ani kodów analitycznych. Przejście do portalu treści lub wysłanie wiadomości e-mail korzysta z odrębnych usług. Informacje o plikach cookie i dodatkowych narzędziach należy sprawdzić również w portalu treści.</p>''')

from html.parser import HTMLParser
class Plain(HTMLParser):
 def __init__(self): super().__init__(); self.parts=[]
 def handle_data(self,data): self.parts.append(data)
 def handle_endtag(self,tag):
  if tag in ['p','h1','h2','dt','dd','li','div']: self.parts.append('\n')
p=Plain();p.feed(terms)
(site/'regulamin.txt').write_text('THE KIOSK - REGULAMIN\n\n'+''.join(p.parts),encoding='utf-8-sig')

(site/'sms-samples.txt').write_text(f'''THE KIOSK POLSKA - ONE-OFF PREMIUM SMS - DRAFT FOR MOBILTEK

All unresolved offer fields must be completed before use. This is sample copy, not a live SMS integration.

MO (customer sends):
{o['keyword']} -> {o['shortcode']}

Offer / price disclosure before paid SMS:
The Kiosk. Wyślij {o['keyword']} na {o['shortcode']}. Cena jednego SMS Premium: {o['price_including_vat']} PLN z VAT. Dostęp: {o['access_period']}. Zakup jednorazowy, bez subskrypcji. Dostawca: {o['provider_name']}. Kontakt: {o['support_email']}, tel. {o['support_phone']}. Regulamin: [TERMS_URL].

MT confirmation (provider must validate actual delivery and charging flow):
The Kiosk: potwierdzamy zakup jednorazowy za {o['price_including_vat']} PLN z VAT. Okres dostępu: {o['access_period']} od udostępnienia dostępu. Twój dostęp: [ACCESS_URL_OR_CODE]. Bez automatycznego odnowienia. {o['provider_name']}. Pomoc: {o['support_email']}, tel. {o['support_phone']}. Warunki zakupu i prawa konsumenta: [DURABLE_CONFIRMATION_URL_OR_ATTACHMENT].

Do not infer withdrawal consent from sending KIOSK. Capture any legally required express consent and acknowledgement separately, with durable evidence and confirmation; otherwise preserve withdrawal rights. A mutable public terms link alone may not be a durable medium. Confirm access period, tariff, shortcode, keyword, supported operators and UKE registration with Mobiltek.
''',encoding='utf-8')
print('Built Polish landing, six legal/help pages, downloads and aligned SMS samples.')
