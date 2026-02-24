pokemon_types =[
  'Weter','Fier', 'Grass', 'Flying', 'Rock',
  'Ground', 'Steel', 'Electric', 'Fairy', 'Ghost',
  'Dark','Dragon', 'Ice', 'Bug', 'Fighting', 'Poison',
  'Psychic', 'Nolmal'
]

from pokemon.models import Type
types = [Type(name=type) for type in pokemon_types]

