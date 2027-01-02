// Compact Run50 / RunCN / RunWorld previews. G is the shared geography in core.js.
function statsGraphic(area, showCities = area === 'world') {
  const ix = ['us','cn','world'].indexOf(area)
  if (ix < 0) return ''
  const {dots,paths} = G
  const world = ix === 2
  const box = ['-70 -18 1140 670','-60 -18 925 610','-42 -22 1164 535'][ix]
  const points = world ? dots : dots.filter(d=>d.area===ix&&!d.half)
  const countries = d=>d.area===0?'usa':d.area===1?(d.key==='cn_hongkong'?'hkg':'chn'):d.key
  const visited = new Set(points.map(d=>world?countries(d):d.key))
  const layers = [[],[]]
  for(const [key,d] of paths[ix]) {
    layers[Number(visited.has(key))].push('<path vector-effect="non-scaling-stroke" d="'+d+'"/>')
  }
  // Equirectangular world with standard parallels at 27 degrees. Apply the
  // same scale to the pins to keep the sites in the right coastal locations.
  const scale = world ? 1.12 : 1

  let markup = '<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" width="100%" height="100%" viewBox="'+box+'" preserveAspectRatio="xMidYMid meet" style="display:block" stroke-linejoin="round" stroke-linecap="round">'
  markup += '<g transform="scale(1 '+scale+')">'
  markup += '<g fill="#d6dce0" stroke="#ffffff" stroke-width="0.8">'+layers[0].join('')+'</g>'
  markup += '<g fill="var(--fill)" stroke="#ffffff" stroke-width="'+(world?.72:.96)+'">'+layers[1].join('')+'</g></g>'
  if (showCities) {
    markup += '<g fill="#f9fcff" stroke="'+(world?'#134879':'#212c35')+'" stroke-width="1.25">'
    for (const d of points) {
      const [cx,cy] = world ? [(d.geo[0]+180)*3,(87-d.geo[1])*3*scale] : d.xy
      markup += '<circle cx="'+cx.toFixed(1)+'" cy="'+cy.toFixed(1)+'" r="'+(world?3.45:4.45)+'"/>'
    }
    markup += '</g>'
  }
  return markup+'</svg>'
}
