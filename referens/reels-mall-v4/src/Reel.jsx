import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, Sequence, interpolate, useCurrentFrame, staticFile, continueRender, delayRender, Easing} from 'remotion';

// Reels-mall v4 = annonsmallen (Beslut 11/12 2026). Tokens exakt ur Heroworks – design system.
export const C = {
  background: 'hsl(350 35% 97%)', card: 'hsl(0 0% 100%)', foreground: 'hsl(236 63% 16%)',
  primary: 'hsl(183 64% 70%)', ink2: 'hsl(300 13% 32%)', accentInk2: 'hsl(268 51% 54%)',
  shadowCard: '0 4px 20px hsl(270 20% 85% / 0.3)',
};
export const FRED = 'Fredoka, sans-serif';
export const INTER = 'Inter, sans-serif';
const R_CARD = 22, R_PILL = 999;

export const useFontsReady = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const css = `
      @font-face{font-family:Fredoka;font-weight:600;src:url(${staticFile('fredoka-600.woff2')}) format('woff2')}
      @font-face{font-family:Fredoka;font-weight:500;src:url(${staticFile('fredoka-500.woff2')}) format('woff2')}
      @font-face{font-family:Inter;font-weight:600;src:url(${staticFile('inter-600.woff2')}) format('woff2')}
      @font-face{font-family:Inter;font-weight:500;src:url(${staticFile('inter-500.woff2')}) format('woff2')}`;
    const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    Promise.all([document.fonts.load('600 80px Fredoka'), document.fonts.load('500 40px Fredoka'), document.fonts.load('600 48px Inter'), document.fonts.load('500 40px Inter')])
      .then(() => continueRender(h)).catch(() => continueRender(h));
  }, [h]);
};

// Tidslinje (30 fps): krok 0–3 s, vändning 3–6 s, lösning 6–9 s, slutkort 9–13,5 s.
export const T = {krok: 90, vandning: 90, losning: 90, slut: 135};
export const TOTAL = T.krok + T.vandning + T.losning + T.slut; // 405 = 13,5 s
const TEXT_END = T.krok + T.vandning + T.losning;

// Ett enda foto genom rad 1–3, långsam push-in 1,00 → 1,05.
const Photo = ({src, pos}) => {
  const f = useCurrentFrame();
  const t = Math.min(1, f / TEXT_END);
  return (
    <AbsoluteFill>
      <Img src={staticFile(src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: pos, transform: `scale(${1 + 0.05 * t})`, transformOrigin: pos}} />
    </AbsoluteFill>
  );
};

// Kort som byggs på: syns från `from` och står kvar. Rad 1 syns komplett på bildruta 0.
const Card = ({from, children}) => {
  const f = useCurrentFrame();
  if (f < from) return null;
  const o = from === 0 ? 1 : interpolate(f - from, [0, 7], [0, 1], {extrapolateRight: 'clamp'});
  const dy = from === 0 ? 0 : interpolate(f - from, [0, 7], [14, 0], {extrapolateRight: 'clamp', easing: Easing.out(Easing.quad)});
  return (
    <div style={{background: C.card, borderRadius: R_CARD, padding: '34px 48px', boxShadow: C.shadowCard, opacity: o, transform: `translateY(${dy}px)`}}>
      {children}
    </div>
  );
};

const L1 = ({children}) => <div style={{fontFamily: FRED, fontWeight: 600, fontSize: 66, lineHeight: 1.12, color: C.foreground}}>{children}</div>;
const L2 = ({children}) => <div style={{fontFamily: FRED, fontWeight: 600, fontSize: 66, lineHeight: 1.12, color: C.accentInk2, marginTop: 6}}>{children}</div>;

const SlutKort = () => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 8], [0, 1], {extrapolateRight: 'clamp'});
  const pill = interpolate(f, [14, 22], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: C.background, justifyContent: 'center', alignItems: 'center', opacity: o}}>
      <Img src={staticFile('heroworks-logo.svg')} style={{height: 300, marginBottom: 52}} />
      <div style={{fontFamily: FRED, fontWeight: 600, fontSize: 78, lineHeight: 1.1, color: C.foreground, textAlign: 'center'}}>Gratis för barnet.<br />Åk 1–3.</div>
      <div style={{marginTop: 56, opacity: pill, background: C.foreground, color: C.card, fontFamily: INTER, fontWeight: 600, fontSize: 40, padding: '26px 48px', borderRadius: R_PILL}}>Starta gratis · heroworks.se</div>
    </AbsoluteFill>
  );
};

export const Reel = (p) => {
  useFontsReady();
  return (
    <AbsoluteFill style={{background: C.background}}>
      <Sequence from={0} durationInFrames={TEXT_END}>
        <Photo src={p.shot.src} pos={p.shot.pos} />
        <div style={{position: 'absolute', left: 72, right: 72, top: 300, display: 'flex', flexDirection: 'column', gap: 22}}>
          <Card from={0}>
            <div style={{fontFamily: FRED, fontWeight: 500, fontSize: 50, lineHeight: 1.1, color: C.ink2, marginBottom: 8}}>{p.krok1}</div>
            <div style={{fontFamily: FRED, fontWeight: 600, fontSize: 88, lineHeight: 1.08, color: C.foreground}}>{p.krok2}</div>
          </Card>
          <Card from={T.krok}><L1>{p.vandning1}</L1><L2>{p.vandning2}</L2></Card>
          <Card from={T.krok + T.vandning}><L1>{p.losning1}</L1><L2>{p.losning2}</L2></Card>
        </div>
      </Sequence>
      <Sequence from={TEXT_END} durationInFrames={T.slut}><SlutKort /></Sequence>
    </AbsoluteFill>
  );
};
