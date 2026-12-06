from django.contrib import admin
from.models import Entrenador, EspeciePokemon, Pokemoncapturado

# Register your models here.


#admin.site.register([EspeciePokemon, Pokemoncapturado])

@admin.register(Entrenador)
class EntrenadorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre' , 'region')
    list_filter = ("region",)
    search_fields = ("nombre", "region")
    fields = ("nombre", "region")
    list_per_page = 4
    readonly_fields = ("id",)

@admin.register(EspeciePokemon)
class EspeciePokemonAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'numero_pokedex')
    search_fields = ("nombre",)

@admin.register(Pokemoncapturado)
class PokemoncapturadoAdmin(admin.ModelAdmin):
    list_display = ('id', 'entrenador', 'especie', 'apodo', 'nivel')


