# Reels-mall v4 = annonsmallen (Beslut 11/12 2026)

Ersätter mall v3 (Vägrar-serien). Ett enda foto genom rad 1–3 med en långsam push-in; texten byggs på rad för rad i vita kort på samma plats (design systemet: papper och bläck, Fredoka 600 på `card`). Ingen scen, inget kvällsknep, ingen barnvy/app-skärm, ingen andra slogan.

Tidslinje (30 fps, 405 bildrutor = 13,5 s): krok 0–3 s (komplett på bildruta 0) → vändning 3–6 s → lösning 6–9 s → slutkort 9–13,5 s (logga, "Gratis för barnet. Åk 1–3.", pillen "Starta gratis · heroworks.se"). All text inom y 250–1480.

Props per reel (`props/*.json`): `krok1` ("När ett barn säger"), `krok2` (barnets replik), `vandning1/2`, `losning1/2`, `shot {src,pos}`.
Test före leverans: läs krok, vändning och lösning högt i följd. Blir det inte en sammanhängande tanke om samma sak, skriv om.

Bygg: `npm i remotion@4 @remotion/cli@4 @remotion/renderer@4 react@18 react-dom@18 @fontsource/fredoka @fontsource/inter`, kopiera woff2 (fredoka 500/600, inter 500/600), fotona ur `foton/` och `referens/brand/heroworks-logo.svg` till `public/`, skriv webbläsarens sökväg i `.browser` och kör `render.sh`. Omslag = bildruta 0 som JPG.
