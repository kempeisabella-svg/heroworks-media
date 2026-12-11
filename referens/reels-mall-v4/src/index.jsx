import React from 'react';
import {registerRoot, Composition} from 'remotion';
import {Reel, TOTAL} from './Reel.jsx';

const defaults = {
  krok1: 'När ett barn säger', krok2: '”Jag är dålig på matte.”',
  vandning1: 'Det är inte oförmåga.', vandning2: 'Det känns överväldigande.',
  losning1: 'Heroworks gör läxan till ett lugnt spel.', losning2: 'Ett litet steg i taget.',
  shot: {src: 'ai_friktion_01.jpg', pos: '50% 50%'},
};

registerRoot(() => (
  <Composition id="Reel" component={Reel} width={1080} height={1920} fps={30} durationInFrames={TOTAL} defaultProps={defaults} />
));
