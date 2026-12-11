###source image
####https://www.freepik.com/free-photo/blue-rectangle-fire-frame-with-black-background_15556732.htm
####
####https://www.vecteezy.com/png/1196059-soap-bubble
####
####
####https://pixabay.com/fr/vectors/cercle-balle-bleu-bulle-3d-sph%C3%A8re-576797/
####
####
####https://pixabay.com/fr/vectors/vert-jaune-rectangle-bouton-vide-7242546/
####
####https://pixabay.com/fr/vectors/vide-rectangle-bouton-pente-mauve-7242601/
####
####https://pixabay.com/fr/vectors/col%C3%A8re-bombe-visage-nerveux-5860296/
####
####https://fr.pngtree.com/element/down?id=NDQ4NDA0OQ==&type=1&time=1716308591&token=MTQ4MzgwMDQ4N2EzMDVmZWRjZTVjNzFlZDljNGRlYjc=&t=0
####
####https://fr.vecteezy.com/png/36182808-rouge-fumee-brouillard
####
####https://emojis.wiki/fr/visage-surpris-avec-la-bouche-ouverte/
####
####Le reste des images sont un montages de nous(modifier) donc se sont les notres ou généré par IA (canva) comme celle du menu
##
##sources sons
##https://pixabay.com/fr/music/optimiste-8-bit-legends-ancient-shrine-200457/
##
##https://pixabay.com/fr/music/search/genre/jeux%20vid%C3%A9o/


import pygame
from pygame import *
from pygame.time import *
import random
from random import *
from pygame.mixer import *



def smileyAnimation(position_smiley_bouche_ferme_X,position_smiley_bouche_ferme_Y,test_animation_smiley,score_taille) :
    """ affichage du smiley avec son animation """
    if test_animation_smiley == False :
        fenetre.blit(image_smiley_bouche_ferme, (position_smiley_bouche_ferme_X, position_smiley_bouche_ferme_Y))
        display.flip()
    if test_animation_smiley == True and score_taille < 20 :
        fenetre.blit(image_smiley_bouche_ouvert, (position_smiley_bouche_ferme_X - 18, position_smiley_bouche_ferme_Y - 43))# les - car le smiley bouche ouverte est plus --> permet de bien le super poser
        display.flip()
    if test_animation_smiley == True and score_taille > 20 and score_taille < 50 :
        fenetre.blit(image_smiley_bouche_ouvert, (position_smiley_bouche_ferme_X - 23, position_smiley_bouche_ferme_Y - 60))# les - car le smiley bouche ouverte est plus --> permet de bien le super poser
        display.flip()
    if test_animation_smiley == True and score_taille > 50 :
        fenetre.blit(image_smiley_bouche_ouvert, (position_smiley_bouche_ferme_X - 30, position_smiley_bouche_ferme_Y - 73))# les - car le smiley bouche ouverte est plus --> permet de bien le super poser
        display.flip()
    return position_smiley_bouche_ferme_X, position_smiley_bouche_ferme_Y


def bombe_mouv(cordonne_bombe_abcisse, cordonne_bombe_ordonee, savoir_temps_bombe, test_affiche_bombe, position_smiley_bouche_ferme_X, position_smiley_bouche_ferme_Y, jeu_marche) :
    """ dirige la mouvement de la bombe, son respon et la détection de quand on la touche """
    cordonne_bombe_ordonee += 1
    if cordonne_bombe_abcisse - position_smiley_bouche_ferme_X > -80 and cordonne_bombe_abcisse - position_smiley_bouche_ferme_X < 30 and cordonne_bombe_ordonee - position_smiley_bouche_ferme_Y > -80 and cordonne_bombe_ordonee - position_smiley_bouche_ferme_Y < 30 :
        test_affiche_bombe = 0
        jeu_marche = 0

    if test_affiche_bombe == 1 :
        fenetre.blit(image_bombe,(cordonne_bombe_abcisse,cordonne_bombe_ordonee))

    if cordonne_bombe_ordonee > savoir_temps_bombe :
        cordonne_bombe_ordonee = 0
        cordonne_bombe_abcisse = randint(70,780)
        savoir_temps_bombe = randint(1500,3500)
        test_affiche_bombe = 1

    return cordonne_bombe_abcisse, cordonne_bombe_ordonee, savoir_temps_bombe, test_affiche_bombe, jeu_marche



def bulle_sucre_1(degat_affiche, cordonnee_abcisse_bulle_1_sucre,cordonnee_ordonee_bulle_1_sucre,position_smiley_bouche_ferme_X,position_smiley_bouche_ferme_Y,verification_bulle_sucre_1,taille_sucre_bulle_1, score_vie_hygienne, score_taille, vitesse):
    """ dirirection de la bulle et renouvelement si elle éclate """
    cordonnee_abcisse_bulle_1_sucre += 0.2 * vitesse # on auguement la vitesse quand on est au niveau 2
    cordonnee_ordonee_bulle_1_sucre += 0.5 * vitesse
    if taille_sucre_bulle_1 == 1 :# detecte quand on est dans la meme zone que la bombe pour la taille 1 des bulles
        fenetre.blit(image_bulle_sucre_1,(cordonnee_abcisse_bulle_1_sucre,cordonnee_ordonee_bulle_1_sucre))
        if cordonnee_abcisse_bulle_1_sucre - position_smiley_bouche_ferme_X > -30 and cordonnee_abcisse_bulle_1_sucre - position_smiley_bouche_ferme_X < 50 and cordonnee_ordonee_bulle_1_sucre - position_smiley_bouche_ferme_Y > -30 and cordonnee_ordonee_bulle_1_sucre - position_smiley_bouche_ferme_Y < 50 :
            cordonnee_abcisse_bulle_1_sucre = 1000
            score_vie_hygienne += 1

    if taille_sucre_bulle_1 == 2  : # same pour la taille 2
        fenetre.blit(image_bulle_sucre_2,(cordonnee_abcisse_bulle_1_sucre,cordonnee_ordonee_bulle_1_sucre))
        if score_taille > 20 and cordonnee_abcisse_bulle_1_sucre - position_smiley_bouche_ferme_X > -60 and cordonnee_abcisse_bulle_1_sucre - position_smiley_bouche_ferme_X < 30 and cordonnee_ordonee_bulle_1_sucre - position_smiley_bouche_ferme_Y > -60 and cordonnee_ordonee_bulle_1_sucre - position_smiley_bouche_ferme_Y < 50 :
            cordonnee_abcisse_bulle_1_sucre = 1000
            score_vie_hygienne += 2
        if score_taille < 20 :
            if cordonnee_abcisse_bulle_1_sucre - position_smiley_bouche_ferme_X > -60 and cordonnee_abcisse_bulle_1_sucre - position_smiley_bouche_ferme_X < 30 and cordonnee_ordonee_bulle_1_sucre - position_smiley_bouche_ferme_Y > -60 and cordonnee_ordonee_bulle_1_sucre - position_smiley_bouche_ferme_Y < 50 :
                cordonnee_abcisse_bulle_1_sucre = 1000
                score_vie_hygienne -= 4
                degat_affiche = 1

    if taille_sucre_bulle_1 == 3 : # same pour la taille 3
        fenetre.blit(image_bulle_sucre_3,(cordonnee_abcisse_bulle_1_sucre,cordonnee_ordonee_bulle_1_sucre))
        if score_taille > 50 and cordonnee_abcisse_bulle_1_sucre - position_smiley_bouche_ferme_X > -75 and cordonnee_abcisse_bulle_1_sucre - position_smiley_bouche_ferme_X < 50 and cordonnee_ordonee_bulle_1_sucre - position_smiley_bouche_ferme_Y > -75 and cordonnee_ordonee_bulle_1_sucre - position_smiley_bouche_ferme_Y < 50 :
            cordonnee_abcisse_bulle_1_sucre = 1000
            score_vie_hygienne += 3
        if score_taille < 50 :
            if cordonnee_abcisse_bulle_1_sucre - position_smiley_bouche_ferme_X > -75 and cordonnee_abcisse_bulle_1_sucre - position_smiley_bouche_ferme_X < 50 and cordonnee_ordonee_bulle_1_sucre - position_smiley_bouche_ferme_Y > -75 and cordonnee_ordonee_bulle_1_sucre - position_smiley_bouche_ferme_Y < 50 :
                cordonnee_abcisse_bulle_1_sucre = 1000
                score_vie_hygienne -= 6
                degat_affiche = 1

    if cordonnee_abcisse_bulle_1_sucre > 870 or cordonnee_ordonee_bulle_1_sucre > 530 : # on regénère la bulle
        verification_bulle_sucre_1 = 1
        cordonnee_abcisse_bulle_1_sucre = randint(50,870)
        cordonnee_ordonee_bulle_1_sucre = 0
    return cordonnee_abcisse_bulle_1_sucre, cordonnee_ordonee_bulle_1_sucre, verification_bulle_sucre_1, score_vie_hygienne, score_taille, degat_affiche


def bulle_sucre_2(degat_affiche, cordonnee_abcisse_bulle_2_sucre,cordonnee_ordonee_bulle_2_sucre,position_smiley_bouche_ferme_X,position_smiley_bouche_ferme_Y,verification_bulle_sucre_2,taille_sucre_bulle_2, score_vie_hygienne, score_taille, vitesse):
    """ dirirection de la bulle et renouvelement si elle éclate """ # meme logique que la fonction précèdente et pour les deux qui suivent
    cordonnee_abcisse_bulle_2_sucre += 0.6 * vitesse
    cordonnee_ordonee_bulle_2_sucre += 0.1 * vitesse
    if taille_sucre_bulle_2 == 1 :
        fenetre.blit(image_bulle_sucre_1,(cordonnee_abcisse_bulle_2_sucre,cordonnee_ordonee_bulle_2_sucre))
        if cordonnee_abcisse_bulle_2_sucre - position_smiley_bouche_ferme_X > -30 and cordonnee_abcisse_bulle_2_sucre - position_smiley_bouche_ferme_X < 50 and cordonnee_ordonee_bulle_2_sucre - position_smiley_bouche_ferme_Y > -30 and cordonnee_ordonee_bulle_2_sucre - position_smiley_bouche_ferme_Y < 50 :
            cordonnee_abcisse_bulle_2_sucre = 1000
            score_vie_hygienne += 1

    if taille_sucre_bulle_2 == 2 :
        fenetre.blit(image_bulle_sucre_2,(cordonnee_abcisse_bulle_2_sucre,cordonnee_ordonee_bulle_2_sucre))
        if score_taille > 20 and cordonnee_abcisse_bulle_2_sucre - position_smiley_bouche_ferme_X > -60 and cordonnee_abcisse_bulle_2_sucre - position_smiley_bouche_ferme_X < 30 and cordonnee_ordonee_bulle_2_sucre - position_smiley_bouche_ferme_Y > -60 and cordonnee_ordonee_bulle_2_sucre - position_smiley_bouche_ferme_Y < 50 :
            cordonnee_abcisse_bulle_2_sucre = 1000
            score_vie_hygienne += 2
        if score_taille < 20 :
            if cordonnee_abcisse_bulle_2_sucre - position_smiley_bouche_ferme_X > -60 and cordonnee_abcisse_bulle_2_sucre - position_smiley_bouche_ferme_X < 30 and cordonnee_ordonee_bulle_2_sucre - position_smiley_bouche_ferme_Y > -60 and cordonnee_ordonee_bulle_2_sucre - position_smiley_bouche_ferme_Y < 50 :
                cordonnee_abcisse_bulle_2_sucre = 1000
                score_vie_hygienne -= 4
                degat_affiche = 1

    if taille_sucre_bulle_2 == 3 :
        fenetre.blit(image_bulle_sucre_3,(cordonnee_abcisse_bulle_2_sucre,cordonnee_ordonee_bulle_2_sucre))
        if score_taille > 50 and cordonnee_abcisse_bulle_2_sucre - position_smiley_bouche_ferme_X > -75 and cordonnee_abcisse_bulle_2_sucre - position_smiley_bouche_ferme_X < 50 and cordonnee_ordonee_bulle_2_sucre - position_smiley_bouche_ferme_Y > -75 and cordonnee_ordonee_bulle_2_sucre - position_smiley_bouche_ferme_Y < 50 :
            cordonnee_abcisse_bulle_2_sucre = 1000
            score_vie_hygienne += 3
        if score_taille < 50 :
            if cordonnee_abcisse_bulle_2_sucre - position_smiley_bouche_ferme_X > -75 and cordonnee_abcisse_bulle_2_sucre - position_smiley_bouche_ferme_X < 50 and cordonnee_ordonee_bulle_2_sucre - position_smiley_bouche_ferme_Y > -75 and cordonnee_ordonee_bulle_2_sucre - position_smiley_bouche_ferme_Y < 50 :
                cordonnee_abcisse_bulle_2_sucre = 1000
                score_vie_hygienne -= 6
                degat_affiche = 1

    if cordonnee_abcisse_bulle_2_sucre > 870 or cordonnee_ordonee_bulle_2_sucre > 530 :
        verification_bulle_sucre_2 = 1
        cordonnee_ordonee_bulle_2_sucre = randint(50,450)
        cordonnee_abcisse_bulle_2_sucre = 50
    return cordonnee_abcisse_bulle_2_sucre, cordonnee_ordonee_bulle_2_sucre, verification_bulle_sucre_2, score_vie_hygienne, score_taille, degat_affiche


def bulle_sucre_3(degat_affiche, cordonnee_abcisse_bulle_3_sucre,cordonnee_ordonee_bulle_3_sucre,position_smiley_bouche_ferme_X,position_smiley_bouche_ferme_Y,verification_bulle_sucre_3,taille_sucre_bulle_3, score_vie_hygienne, score_taille, vitesse):
    """ dirirection de la bulle et renouvelement si elle éclate """
    cordonnee_abcisse_bulle_3_sucre -= 0.2 * vitesse
    cordonnee_ordonee_bulle_3_sucre += 0.4 * vitesse
    if taille_sucre_bulle_3 == 1 :
        fenetre.blit(image_bulle_sucre_1,(cordonnee_abcisse_bulle_3_sucre,cordonnee_ordonee_bulle_3_sucre))
        if cordonnee_abcisse_bulle_3_sucre - position_smiley_bouche_ferme_X > -30 and cordonnee_abcisse_bulle_3_sucre - position_smiley_bouche_ferme_X < 50 and cordonnee_ordonee_bulle_3_sucre - position_smiley_bouche_ferme_Y > -30 and cordonnee_ordonee_bulle_3_sucre - position_smiley_bouche_ferme_Y < 50 :
            cordonnee_abcisse_bulle_3_sucre = 1000
            score_vie_hygienne += 1

    if taille_sucre_bulle_3 == 2 :
        fenetre.blit(image_bulle_sucre_2,(cordonnee_abcisse_bulle_3_sucre,cordonnee_ordonee_bulle_3_sucre))
        if score_taille > 20 and cordonnee_abcisse_bulle_3_sucre - position_smiley_bouche_ferme_X > -60 and cordonnee_abcisse_bulle_3_sucre - position_smiley_bouche_ferme_X < 30 and cordonnee_ordonee_bulle_3_sucre - position_smiley_bouche_ferme_Y > -60 and cordonnee_ordonee_bulle_3_sucre - position_smiley_bouche_ferme_Y < 50 :
            cordonnee_abcisse_bulle_3_sucre = 1000
            score_vie_hygienne += 2
        if score_taille < 20 :
            if cordonnee_abcisse_bulle_3_sucre - position_smiley_bouche_ferme_X > -60 and cordonnee_abcisse_bulle_3_sucre - position_smiley_bouche_ferme_X < 30 and cordonnee_ordonee_bulle_3_sucre - position_smiley_bouche_ferme_Y > -60 and cordonnee_ordonee_bulle_3_sucre - position_smiley_bouche_ferme_Y < 50 :
                cordonnee_abcisse_bulle_3_sucre = 1000
                score_vie_hygienne -= 4
                degat_affiche = 1

    if taille_sucre_bulle_3 == 3 :
        fenetre.blit(image_bulle_sucre_3,(cordonnee_abcisse_bulle_3_sucre,cordonnee_ordonee_bulle_3_sucre))
        if score_taille > 50 and  cordonnee_abcisse_bulle_3_sucre - position_smiley_bouche_ferme_X > -75 and cordonnee_abcisse_bulle_3_sucre - position_smiley_bouche_ferme_X < 50 and cordonnee_ordonee_bulle_3_sucre - position_smiley_bouche_ferme_Y > -75 and cordonnee_ordonee_bulle_3_sucre - position_smiley_bouche_ferme_Y < 50 :
            cordonnee_abcisse_bulle_3_sucre = 1000
            score_vie_hygienne += 3
        if score_taille < 50 :
            if cordonnee_abcisse_bulle_3_sucre - position_smiley_bouche_ferme_X > -75 and cordonnee_abcisse_bulle_3_sucre - position_smiley_bouche_ferme_X < 50 and cordonnee_ordonee_bulle_3_sucre - position_smiley_bouche_ferme_Y > -75 and cordonnee_ordonee_bulle_3_sucre - position_smiley_bouche_ferme_Y < 50 :
                cordonnee_abcisse_bulle_3_sucre = 1000
                score_vie_hygienne -= 6
                degat_affiche = 1

    if cordonnee_abcisse_bulle_3_sucre < 50 or cordonnee_ordonee_bulle_3_sucre > 530 :
        verification_bulle_sucre_3 = 1
        cordonnee_abcisse_bulle_3_sucre = randint(50,870)
        cordonnee_ordonee_bulle_3_sucre = 30
    return cordonnee_abcisse_bulle_3_sucre, cordonnee_ordonee_bulle_3_sucre, verification_bulle_sucre_3, score_vie_hygienne, score_taille, degat_affiche


def bulle_sucre_4(degat_affiche, cordonnee_abcisse_bulle_4_sucre,cordonnee_ordonee_bulle_4_sucre,position_smiley_bouche_ferme_X,position_smiley_bouche_ferme_Y,verification_bulle_sucre_4,taille_sucre_bulle_4, score_vie_hygienne, score_taille, vitesse):
    """ dirirection de la bulle et renouvelement si elle éclate """
    cordonnee_abcisse_bulle_4_sucre += 0.2 * vitesse
    cordonnee_ordonee_bulle_4_sucre -= 0.5 * vitesse
    if taille_sucre_bulle_4 == 1 :
        fenetre.blit(image_bulle_sucre_1,(cordonnee_abcisse_bulle_4_sucre,cordonnee_ordonee_bulle_4_sucre))
        if cordonnee_abcisse_bulle_4_sucre - position_smiley_bouche_ferme_X > -30 and cordonnee_abcisse_bulle_4_sucre - position_smiley_bouche_ferme_X < 50 and cordonnee_ordonee_bulle_4_sucre - position_smiley_bouche_ferme_Y > -30 and cordonnee_ordonee_bulle_4_sucre - position_smiley_bouche_ferme_Y < 50 :
            cordonnee_abcisse_bulle_4_sucre = 1000
            score_vie_hygienne += 1

    if taille_sucre_bulle_4 == 2 :
        fenetre.blit(image_bulle_sucre_2,(cordonnee_abcisse_bulle_4_sucre,cordonnee_ordonee_bulle_4_sucre))
        if score_taille > 20 and cordonnee_abcisse_bulle_4_sucre - position_smiley_bouche_ferme_X > -60 and cordonnee_abcisse_bulle_4_sucre - position_smiley_bouche_ferme_X < 30 and cordonnee_ordonee_bulle_4_sucre - position_smiley_bouche_ferme_Y > -60 and cordonnee_ordonee_bulle_4_sucre - position_smiley_bouche_ferme_Y < 50 :
            cordonnee_abcisse_bulle_4_sucre = 1000
            score_vie_hygienne += 2
        if score_taille < 20 :
            if cordonnee_abcisse_bulle_4_sucre - position_smiley_bouche_ferme_X > -60 and cordonnee_abcisse_bulle_4_sucre - position_smiley_bouche_ferme_X < 30 and cordonnee_ordonee_bulle_4_sucre - position_smiley_bouche_ferme_Y > -60 and cordonnee_ordonee_bulle_4_sucre - position_smiley_bouche_ferme_Y < 50 :
                cordonnee_abcisse_bulle_4_sucre = 1000
                score_vie_hygienne -= 4
                degat_affiche = 1

    if taille_sucre_bulle_4 == 3 :
        fenetre.blit(image_bulle_sucre_3,(cordonnee_abcisse_bulle_4_sucre,cordonnee_ordonee_bulle_4_sucre))
        if score_taille > 50 and cordonnee_abcisse_bulle_4_sucre - position_smiley_bouche_ferme_X > -75 and cordonnee_abcisse_bulle_4_sucre - position_smiley_bouche_ferme_X < 50 and cordonnee_ordonee_bulle_4_sucre - position_smiley_bouche_ferme_Y > -75 and cordonnee_ordonee_bulle_4_sucre - position_smiley_bouche_ferme_Y < 50 :
            cordonnee_abcisse_bulle_4_sucre = 1000
            score_vie_hygienne += 3
        if score_taille < 50 :
            if cordonnee_abcisse_bulle_4_sucre - position_smiley_bouche_ferme_X > -75 and cordonnee_abcisse_bulle_4_sucre - position_smiley_bouche_ferme_X < 50 and cordonnee_ordonee_bulle_4_sucre - position_smiley_bouche_ferme_Y > -75 and cordonnee_ordonee_bulle_4_sucre - position_smiley_bouche_ferme_Y < 50 :
                cordonnee_abcisse_bulle_4_sucre = 1000
                score_vie_hygienne -= 6
                degat_affiche = 1

    if cordonnee_abcisse_bulle_4_sucre > 870 or cordonnee_ordonee_bulle_4_sucre < 50 :
        verification_bulle_sucre_4 = 1
        cordonnee_abcisse_bulle_4_sucre = randint(50,870)
        cordonnee_ordonee_bulle_4_sucre = 530
    return cordonnee_abcisse_bulle_4_sucre, cordonnee_ordonee_bulle_4_sucre, verification_bulle_sucre_4, score_vie_hygienne, score_taille, degat_affiche






pygame.init()
largeur = 940
hauteur = 600
fenetre = display.set_mode((largeur,hauteur))
display.set_caption("Jeu des BUULLES")
pygame.key.set_repeat(100, 20)
#fond de base sur le jeux quand on touche les bords bleu on meurt et les bulles explosent
image_fond_noir_bleu = image.load("image/fond_bleute2.jpg").convert()
fenetre.blit(image_fond_noir_bleu, (0,0))
#image bulle taille 1
image_bulle = image.load("image/bulleP.png").convert_alpha()
fenetre.blit(image_bulle,(100,400))
#image bulle taille 1
image_bulle_2 = image.load("image/bulleP2.png").convert_alpha()

#image bulle taille 1
image_bulle_3 = image.load("image/bulleP3.png").convert_alpha()

#image bombe
image_bombe = image.load("image/bombe.png").convert_alpha()

#bulle sucre image
image_bulle_sucre_1 = image.load("image/bulle_sucre_1.png").convert_alpha()
image_bulle_sucre_2 = image.load("image/bulle_sucre_2.png").convert_alpha()
image_bulle_sucre_3 = image.load("image/bulle_sucre_3.png").convert_alpha()

#image fumee rouge pour les degats
image_degat = image.load("image/degat.png").convert_alpha()


#Iliass
BLANC = (255, 255, 255)
BLEU = (0, 0, 255)
NOIR = (0, 0, 0)
rouge = (255,0,0)

image1 = image.load("image/tempsnip.png")
fenetre.blit(image1,(0,0))
# importation des sons
son = mixer.Sound("sons/gemnerique.ogg")
son.play()

son_fin = mixer.Sound("sons/game_over.ogg")

son_jouer = 0 # on le seulement si égale à 1 donc on limite le nombre de clic

# Coordonnées des zones de chaque bouton
niveau_1 = pygame.Rect(290, 242, 345,80)
niveau_2 = pygame.Rect(290, 328, 345, 80)
regles = pygame.Rect(290, 414, 345, 80)
exit_button = pygame.Rect(290, 491, 345, 80)
regle_2 = pygame.Rect(740,481, 100, 70)
regle_3 = pygame.Rect(50,481, 100, 70)
button_gagner_menu = pygame.Rect(376, 445, 165, 45)

ecran_accueil = 0 # 0 affiché , 1 pas affiché
ecran_regle = 1 # 0 affiché , 1 pas affiché
ecran_gameover = 1 # 0 affiché , 1 pas affiché
jeu_marche = 1 # 1 le jeu marche, 0 il est arreter
fin_jeu =  1 # 1 il marche, 0 il est arreter, 3 gagne

# création des variables
cordonnee_abcisse_bulle_1_sucre = 0
cordonnee_ordonee_bulle_1_sucre = 0

cordonnee_abcisse_bulle_2_sucre = 0
cordonnee_ordonee_bulle_2_sucre = 0

cordonnee_abcisse_bulle_3_sucre = 0
cordonnee_ordonee_bulle_3_sucre = 0

cordonnee_abcisse_bulle_4_sucre = 0
cordonnee_ordonee_bulle_4_sucre = 0

#cordonnee bombe
cordonne_bombe_abcisse = 200
cordonne_bombe_ordonee = 0

#taille bulle de sucre
taille_sucre_bulle_1 = 1
taille_sucre_bulle_2 = 2
taille_sucre_bulle_3 = 1
taille_sucre_bulle_4 = 3

#niveau choix
niveau = 1

#vitesse des bulles
vitesse = 1

#variable des dégats
degat_affiche = 0
degat_compte  = 0

#si on lance le jeux 0= non et 1 = oui le jeux peut démarrer (permet de retarder les bulles pour ne pas se les prendres dès le début et ne pas mourir)
lancement = 0

test_affiche_bombe = 1 # si 0 on affiche pas si 1 on affiche la bombe

#bulle sucre manger (1) ou pas (0)
verification_bulle_sucre_1 = 0
verification_bulle_sucre_2 = 0
verification_bulle_sucre_3 = 0
verification_bulle_sucre_4 = 0

#image smiley bouche ferme
position_smiley_bouche_ferme_X = 300
position_smiley_bouche_ferme_Y = 300
image_smiley_bouche_ferme = image.load("image/smiley boucche ferme qui sourit2.png").convert_alpha()
fenetre.blit(image_smiley_bouche_ferme, (position_smiley_bouche_ferme_X, position_smiley_bouche_ferme_Y))

#image smialy bouge ouvert (mange)
image_smiley_bouche_ouvert = image.load("image/smiley_bouche_ouverte2.png").convert_alpha()
fenetre.blit(image_smiley_bouche_ouvert, (position_smiley_bouche_ferme_X, position_smiley_bouche_ferme_Y))

#image score vie
image_score_vie = image.load("image/score_vie.png").convert_alpha()
image_score_vie_X = 830
image_score_vie_Y = 10

position_texte_vie = (902,22)

#image score vie
image_score_taille = image.load("image/score_taille.png").convert_alpha()
image_score_taille_X = 830
image_score_taille_Y = 50
# pour le score
position_texte_taille = (900,62)
police = font.Font(None,40)

#ecriture score
policeScore = font.Font(None,28)
texteScoreVie = policeScore.render("Vie: ",1,rouge)
texteScoreTaille = policeScore.render("Taille : ",1,rouge)
position_texteScoreVie  = (850,22)
position_texteScoreTaille  = (833,62)


# pour savoir à quellle moment on fait réaparaitre la bombe
savoir_temps_bombe = 2000



testClavierouSouris = 0 # variable qui sert à savoir si on utilise le clavier (1) ou souris (2
display.flip()


# partie variable en tout genre
Coordonnee_bulleP_Abscisse = randint(60,870)
Coordonnee_bulleP_Ordonnee = 0

score_vie_hygienne = 1
score_taille = 1

#abcisse des bulles (oblige d'être cree avant)
Cordonnee_bulleP_Abcisse_2 = 0
Cordonnee_bulleP_Abcisse_3 = 0
Cordonnee_bulleP_Abcisse_4 = 0
Cordonnee_bulleP_Abcisse_5 = 0
#ordonnee des bulles (oblige d'être cree avant)
Coordonnee_bulleP_Ordonnee_2 = 0
Coordonnee_bulleP_Ordonnee_3 = 600
Coordonnee_bulleP_Ordonnee_4 = 0
Coordonnee_bulleP_Ordonnee_5 = 600

# variable qui verifie si la bulle a ete mange 0=pas mange; 1 = mange
verification_tour_Z = 0
verification_tour_0 = 0
verification_tour_1 = 0
verification_tour_2 = 0
verification_tour_3 = 0
# taille des bulles au depard elles sont toutes à 1 = plus petit puis ensuite genere aleatoirement entre 1 et 3
gene_taille_bulle_2 = 1
gene_taille_bulle_3 = 1
gene_taille_bulle_4 = 1
gene_taille_bulle_5 = 1


gene_nombre_bulle = 0
compteur_choix_bulle = 0
test_entrer = False
compteur_bulle_programme = 0 #bulle de lancement invisible
continuer = 1
compteur_animation = 0 # sert à savoir si on affiche un smiley bouche ouverte ou ferme(qui sourit)





while continuer :
    if jeu_marche == 1 and ecran_accueil == 1 :
        # affichage score
        fenetre.blit(image_fond_noir_bleu, (0,0))
        fenetre.blit(image_score_vie, (image_score_vie_X, image_score_vie_Y))
        fenetre.blit(image_score_taille, (image_score_taille_X, image_score_taille_Y))
        texte_taille = police.render(str(score_taille),1,rouge)
        texte_vie = police.render(str(score_vie_hygienne),1,rouge)
        fenetre.blit(texte_taille,(position_texte_taille))
        fenetre.blit(texte_vie,(position_texte_vie))
        fenetre.blit(texteScoreVie,(position_texteScoreVie))
        fenetre.blit(texteScoreTaille,(position_texteScoreTaille))

    compteur_choix_bulle += 1

    if score_taille > 79 and score_vie_hygienne > 9 and fin_jeu == 1 :
        # quand on atteint le score suffisant, on gagne le jeu
        fin_jeu = 0
        compteur_bulle_programme = 599
        score_taille = 1
        score_vie_hygienne = 1
        gene_nombre_bulle = 0
        compteur_choix_bulle = 0
        ecran_accueil = 3
        image_gagner = image.load("image/gagner2.PNG")
        fenetre.blit(image_gagner, (0, 0))
        display.flip()



    if score_taille < 1 or score_vie_hygienne < 1 :
        # quand notre score est inférieur à 1 on perd
        fin_jeu = 0
        ecran_gameover = 0
        jeu_marche = 0
        image2 = image.load("image/game_over.JPG")
        fenetre.blit(image2, (0, 0))
        son.stop()
        son_fin.play()
        display.flip()

    if fin_jeu == 0 :
        # change les variable pour la fin du jeu quand on perd ou gagne
        jeu_marche = 0
        compteur_bulle_programme = 599

        score_taille = 1
        score_vie_hygienne = 1

        gene_nombre_bulle = 0
        compteur_choix_bulle = 0

    if niveau == 2 :
        # lance le jeu au niveau 2 avec ce qui evolue
        vitesse = 1.8
        if jeu_marche == 1 and test_entrer == True :
            cordonne_bombe_abcisse, cordonne_bombe_ordonee, savoir_temps_bombe, test_affiche_bombe, jeu_marche = bombe_mouv(cordonne_bombe_abcisse, cordonne_bombe_ordonee, savoir_temps_bombe, test_affiche_bombe,position_smiley_bouche_ferme_X, position_smiley_bouche_ferme_Y, jeu_marche)
            if jeu_marche == 0 :
                fin_jeu = 0
                ecran_gameover = 0
                jeu_marche = 0
                son.stop()
                son_fin.play()
                image2 = image.load("image/game_over.JPG")
                fenetre.blit(image2, (0, 0))
                display.flip()

    if niveau == 1 :
        # lance le jeu au niveau 1
        vitesse = 1
    if degat_affiche == 1 and ecran_gameover != 0 and jeu_marche == 1 : #  affiche le filtre rouge
        fenetre.blit(image_degat, (0,200))
        degat_compte += 1
        if degat_compte == 60 :
            # affiche les dégats quelques millisecondes
            degat_affiche = 0
            degat_compte = 0

    # partie : pour faire clignoter le smiley permet d'alterber la superposition du smiley
    compteur_animation += 1
    if jeu_marche == 1 and compteur_animation > 150 :
        test_animation_smiley = False
    if jeu_marche == 1 and compteur_animation < 150 :
        test_animation_smiley = True
    if jeu_marche == 1 and compteur_animation > 300 :
        compteur_animation = 0

    # partie : bulle de depard, toujour a la même trajectoire CHEAT CODE du jeu, modifier les paramètres si veut jouer en normal
    if jeu_marche == 1 and Coordonnee_bulleP_Ordonnee > 520 or Coordonnee_bulleP_Ordonnee < 70 :
        Coordonnee_bulleP_Ordonnee = 900 # mettre à plus de 700 pour la sortir du jeux
        Coordonnee_bulleP_Abscisse = 70
    if jeu_marche == 1 and verification_tour_Z == 0 :
        fenetre.blit(image_bulle,(Coordonnee_bulleP_Abscisse,Coordonnee_bulleP_Ordonnee))
        Coordonnee_bulleP_Abscisse += 0.3
        Coordonnee_bulleP_Ordonnee += 0.3

    # partie : lancement des autres bulles
    if jeu_marche == 1 and lancement == 1 or verification_tour_0 == 3 :
        lancement = 0
        fin_jeu = 1
        compteur_bulle_programme += 1
        ecran_accueil = 1
        test_entrer = True # au bout d'un certain temps on peut genère  les bulles
        liste_cordonnee_AB = []
        liste_cordonnee_OR = []
        verification_tour_Z = 0
        verification_tour_0 = 0
        verification_tour_1 = 0
        verification_tour_2 = 0
        verification_tour_3 = 0
        nombre_gene_tour = randint(2,4) # genère le nombre de bulle

        for i in range(0,nombre_gene_tour) : # genere les coordonnes aleatoire des bulles
            Cordonnee_AB_gene = randint(71,870)
            Cordonnee_OR_gene = randint(71,525)

            liste_cordonnee_AB.append(Cordonnee_AB_gene)# on stoke les premères coordonnes dans des variables
            liste_cordonnee_OR.append(Cordonnee_OR_gene)

    if compteur_bulle_programme == 5 : # retarde le jeux pour avoir le temps de voir ou sont situé les bulles seulement au début du jeux
        time.delay(1000)
    if jeu_marche == 1 and test_entrer == True : # compteur qui sert au lancement du jeu
        compteur_bulle_programme += 1





        #partie choix des bulles de sucre
        if jeu_marche == 1 and compteur_choix_bulle > 800 :
            gene_nombre_bulle = randint(1,4) # génère le nombre de bulles génèrer entre 1 et 4
            compteur_choix_bulle = 0

        if jeu_marche == 1 and gene_nombre_bulle > 3 or cordonnee_abcisse_bulle_4_sucre < 865 and cordonnee_ordonee_bulle_4_sucre > 50 :
            # si elle est génèrer alors on appelle la fonction de cette bulle
            cordonnee_abcisse_bulle_4_sucre, cordonnee_ordonee_bulle_4_sucre, verification_bulle_sucre_4, score_vie_hygienne, score_taille, degat_affiche = bulle_sucre_4(degat_affiche, cordonnee_abcisse_bulle_4_sucre,cordonnee_ordonee_bulle_4_sucre,position_smiley_bouche_ferme_X,position_smiley_bouche_ferme_Y,verification_bulle_sucre_4,taille_sucre_bulle_4, score_vie_hygienne, score_taille, vitesse)
        if jeu_marche == 1 and verification_bulle_sucre_4 == 1 :
            taille_sucre_bulle_4 = randint(1,3)
            verification_bulle_sucre_4 = 0
            print("point de vie :",score_vie_hygienne)


        if jeu_marche == 1 and gene_nombre_bulle > 2 or cordonnee_abcisse_bulle_3_sucre > 50 and cordonnee_ordonee_bulle_3_sucre < 525 :
            # same
            cordonnee_abcisse_bulle_3_sucre, cordonnee_ordonee_bulle_3_sucre, verification_bulle_sucre_3, score_vie_hygienne, score_taille, degat_affiche = bulle_sucre_3(degat_affiche, cordonnee_abcisse_bulle_3_sucre,cordonnee_ordonee_bulle_3_sucre,position_smiley_bouche_ferme_X,position_smiley_bouche_ferme_Y,verification_bulle_sucre_3,taille_sucre_bulle_3, score_vie_hygienne, score_taille, vitesse)
        if jeu_marche == 1 and verification_bulle_sucre_3 == 1 :
            taille_sucre_bulle_3 = randint(1,3)
            verification_bulle_sucre_3 = 0
            print("point de vie :",score_vie_hygienne)


        if jeu_marche == 1 and gene_nombre_bulle > 1 or cordonnee_abcisse_bulle_2_sucre < 865 and cordonnee_ordonee_bulle_2_sucre < 525 :
            # pareil
            cordonnee_abcisse_bulle_2_sucre, cordonnee_ordonee_bulle_2_sucre, verification_bulle_sucre_2, score_vie_hygienne, score_taille, degat_affiche = bulle_sucre_2(degat_affiche, cordonnee_abcisse_bulle_2_sucre,cordonnee_ordonee_bulle_2_sucre,position_smiley_bouche_ferme_X,position_smiley_bouche_ferme_Y,verification_bulle_sucre_2,taille_sucre_bulle_2, score_vie_hygienne, score_taille, vitesse)
        if jeu_marche == 1 and verification_bulle_sucre_2 == 1 :
            taille_sucre_bulle_2 = randint(1,3)
            verification_bulle_sucre_2 = 0
            print("point de vie :",score_vie_hygienne)


        if jeu_marche == 1 and gene_nombre_bulle > 0 or cordonnee_abcisse_bulle_1_sucre < 865 and cordonnee_ordonee_bulle_1_sucre < 525 :
            # pareil
            cordonnee_abcisse_bulle_1_sucre, cordonnee_ordonee_bulle_1_sucre, verification_bulle_sucre_1, score_vie_hygienne, score_taille, degat_affiche = bulle_sucre_1(degat_affiche, cordonnee_abcisse_bulle_1_sucre,cordonnee_ordonee_bulle_1_sucre,position_smiley_bouche_ferme_X,position_smiley_bouche_ferme_Y,verification_bulle_sucre_1,taille_sucre_bulle_1, score_vie_hygienne, score_taille, vitesse)
        if jeu_marche == 1 and verification_bulle_sucre_1 == 1 :
            taille_sucre_bulle_1 = randint(1,3)
            verification_bulle_sucre_1 = 0
            print("point de vie :",score_vie_hygienne)









         # partie :     DIRECTION DES BULLES

         # chaqu'un des 4 blocks suivant s'occupent du mouvement d'une bulle si elle est genèree  /  même logique pour les 4 blocks
        if jeu_marche == 1 and nombre_gene_tour > 0 and verification_tour_0 == 0 :
            Coordonnee_bulleP_Ordonnee_2 += 0.9 * vitesse
            Cordonnee_bulleP_Abcisse_2 = liste_cordonnee_AB[0] # récupère les coordonnee de la bulle
            if gene_taille_bulle_2 == 1 :#bulle petite taille affiche
                fenetre.blit(image_bulle,(Cordonnee_bulleP_Abcisse_2,Coordonnee_bulleP_Ordonnee_2))
            if gene_taille_bulle_2 == 2 :#bulle moyenne taille affiche
                fenetre.blit(image_bulle_2,(Cordonnee_bulleP_Abcisse_2,Coordonnee_bulleP_Ordonnee_2))
            if gene_taille_bulle_2 == 3 :#bulle garnde taille affiche
                fenetre.blit(image_bulle_3,(Cordonnee_bulleP_Abcisse_2,Coordonnee_bulleP_Ordonnee_2))
            if Coordonnee_bulleP_Ordonnee_2 > 525 : #si elle arrive en bas de la fenetre elles disparaient
                gene_taille_bulle_2 = randint(1,3)#genère la taille des bulle
                verification_tour_0 = 1
        if jeu_marche == 1 and nombre_gene_tour > 0 and verification_tour_0 == 1 :
            Coordonnee_bulleP_Ordonnee_2 += 0.5 * vitesse
            if gene_taille_bulle_2 == 1 : # affichage de la bulle en fonction de sa taille de 1 à 3
                fenetre.blit(image_bulle,(Cordonnee_bulleP_Abcisse_2,Coordonnee_bulleP_Ordonnee_2))
            if gene_taille_bulle_2 == 2 :
                fenetre.blit(image_bulle_2,(Cordonnee_bulleP_Abcisse_2,Coordonnee_bulleP_Ordonnee_2))
            if gene_taille_bulle_2 == 3 :
                fenetre.blit(image_bulle_3,(Cordonnee_bulleP_Abcisse_2,Coordonnee_bulleP_Ordonnee_2))
            if Coordonnee_bulleP_Ordonnee_2 > 525 :
                gene_taille_bulle_2 = randint(1,3) # regénère sa taille
                Cordonnee_bulleP_Abcisse_2 = randint(70,870)# elle reaparait à un abcisse aleatoire
                Coordonnee_bulleP_Ordonnee_2 = 70

        # meme logique que le bloque d'avant
        if jeu_marche == 1 and nombre_gene_tour > 1 and verification_tour_1 == 0 :
            Cordonnee_bulleP_Abcisse_3 = liste_cordonnee_AB[1]
            if gene_taille_bulle_3 == 1 :
                fenetre.blit(image_bulle,(Cordonnee_bulleP_Abcisse_3,Coordonnee_bulleP_Ordonnee_3))
            if gene_taille_bulle_3 == 2 :
                fenetre.blit(image_bulle_2,(Cordonnee_bulleP_Abcisse_3,Coordonnee_bulleP_Ordonnee_3))
            if gene_taille_bulle_3 == 3 :
                fenetre.blit(image_bulle_3,(Cordonnee_bulleP_Abcisse_3,Coordonnee_bulleP_Ordonnee_3))
            Coordonnee_bulleP_Ordonnee_3 -= 0.7 * vitesse
            Cordonnee_bulleP_Abcisse_3 += 0.5 * vitesse
            if Coordonnee_bulleP_Ordonnee_3 < 40 or Cordonnee_bulleP_Abcisse_3 > 870 :
                gene_taille_bulle_3 = randint(1,3)
                verification_tour_1 = 1
        if jeu_marche == 1 and nombre_gene_tour > 0 and verification_tour_1 == 1 :
            Coordonnee_bulleP_Ordonnee_3 -= 0.7 * vitesse
            Cordonnee_bulleP_Abcisse_3 += 0.5 * vitesse
            if gene_taille_bulle_3 == 1 :
                fenetre.blit(image_bulle,(Cordonnee_bulleP_Abcisse_3,Coordonnee_bulleP_Ordonnee_3))
            if gene_taille_bulle_3 == 2 :
                fenetre.blit(image_bulle_2,(Cordonnee_bulleP_Abcisse_3,Coordonnee_bulleP_Ordonnee_3))
            if gene_taille_bulle_3 == 3 :
                fenetre.blit(image_bulle_3,(Cordonnee_bulleP_Abcisse_3,Coordonnee_bulleP_Ordonnee_3))
            if Coordonnee_bulleP_Ordonnee_3 < 40 or Cordonnee_bulleP_Abcisse_3 > 870 :
                gene_taille_bulle_3 = randint(1,3)
                Cordonnee_bulleP_Abcisse_3 = randint(50,870)
                Coordonnee_bulleP_Ordonnee_3 = 525

        # same
        if jeu_marche == 1 and nombre_gene_tour > 2 and verification_tour_2 == 0 :
            Cordonnee_bulleP_Abcisse_4 = liste_cordonnee_AB[2]
            if gene_taille_bulle_4 == 1 :
                fenetre.blit(image_bulle,(Cordonnee_bulleP_Abcisse_4,Coordonnee_bulleP_Ordonnee_4))
            if gene_taille_bulle_4 == 2 :
                fenetre.blit(image_bulle_2,(Cordonnee_bulleP_Abcisse_4,Coordonnee_bulleP_Ordonnee_4))
            if gene_taille_bulle_4 == 3 :
                fenetre.blit(image_bulle_3,(Cordonnee_bulleP_Abcisse_4,Coordonnee_bulleP_Ordonnee_4))
            Coordonnee_bulleP_Ordonnee_4 += 0.6 * vitesse
            Cordonnee_bulleP_Abcisse_4 -= 0.5  * vitesse
            if Coordonnee_bulleP_Ordonnee_4 > 525 or Cordonnee_bulleP_Abcisse_4 < 30 :
                gene_taille_bulle_4 = randint(1,3)
                verification_tour_2 = 1
        if jeu_marche == 1 and nombre_gene_tour > 0 and verification_tour_2 == 1 :
            Coordonnee_bulleP_Ordonnee_4 += 0.6  * vitesse
            Cordonnee_bulleP_Abcisse_4 -= 0.5  * vitesse
            if gene_taille_bulle_4 == 1 :
                fenetre.blit(image_bulle,(Cordonnee_bulleP_Abcisse_4,Coordonnee_bulleP_Ordonnee_4))
            if gene_taille_bulle_4 == 2 :
                fenetre.blit(image_bulle_2,(Cordonnee_bulleP_Abcisse_4,Coordonnee_bulleP_Ordonnee_4))
            if gene_taille_bulle_4 == 3 :
                fenetre.blit(image_bulle_3,(Cordonnee_bulleP_Abcisse_4,Coordonnee_bulleP_Ordonnee_4))
            if Coordonnee_bulleP_Ordonnee_4 > 525 or Cordonnee_bulleP_Abcisse_4 < 30 :
                gene_taille_bulle_4 = randint(1,3)
                Cordonnee_bulleP_Abcisse_4 = randint(70,870)
                Coordonnee_bulleP_Ordonnee_4 = 50

        # same
        if jeu_marche == 1 and nombre_gene_tour > 3 and verification_tour_3 == 0 :
            Cordonnee_bulleP_Abcisse_5 = liste_cordonnee_AB[3]
            if gene_taille_bulle_5 == 1 :
                fenetre.blit(image_bulle,(Cordonnee_bulleP_Abcisse_5,Coordonnee_bulleP_Ordonnee_5))
            if gene_taille_bulle_5 == 2 :
                fenetre.blit(image_bulle_2,(Cordonnee_bulleP_Abcisse_5,Coordonnee_bulleP_Ordonnee_5))
            if gene_taille_bulle_5 == 3 :
                fenetre.blit(image_bulle_3,(Cordonnee_bulleP_Abcisse_5,Coordonnee_bulleP_Ordonnee_5))
            Coordonnee_bulleP_Ordonnee_5 -= 0.8 * vitesse
            if Coordonnee_bulleP_Ordonnee_5 < 40 :
                gene_taille_bulle_5 = randint(1,3)
                verification_tour_3 = 1
        if jeu_marche == 1 and nombre_gene_tour > 3 and verification_tour_3 == 1 :
            Coordonnee_bulleP_Ordonnee_5 -= 0.8 * vitesse
            if gene_taille_bulle_5 == 1 :
                fenetre.blit(image_bulle,(Cordonnee_bulleP_Abcisse_5,Coordonnee_bulleP_Ordonnee_5))
            if gene_taille_bulle_5 == 2 :
                fenetre.blit(image_bulle_2,(Cordonnee_bulleP_Abcisse_5,Coordonnee_bulleP_Ordonnee_5))
            if gene_taille_bulle_5 == 3 :
                fenetre.blit(image_bulle_3,(Cordonnee_bulleP_Abcisse_5,Coordonnee_bulleP_Ordonnee_5))
            if Coordonnee_bulleP_Ordonnee_5 < 40 :
                gene_taille_bulle_5 = randint(1,3)
                Cordonnee_bulleP_Abcisse_5 = randint(50,870)
                Coordonnee_bulleP_Ordonnee_5 = 525






    # partie : affichage
    if jeu_marche == 1 and ecran_accueil == 1 and ecran_gameover == 1 and ecran_regle == 1 :
        # on affiche le smiely si le jeu est lance
        smileyAnimation(position_smiley_bouche_ferme_X,position_smiley_bouche_ferme_Y,test_animation_smiley,score_taille)

    if jeu_marche == 1 and ecran_accueil == 0 and ecran_gameover == 1 and ecran_regle == 1 :
        # affiche le fond si le jeu est lance
        fenetre.blit(image1,(0,0))
    display.flip()


    for event in pygame.event.get(): # partie interaction traitement
        if testClavierouSouris == 2 and event.type == MOUSEMOTION : # si egale à 2 on est en mode souris sinon clavier
            pointclic = mouse.get_pos()
            position_smiley_bouche_ferme_X = pointclic[0] - 25 # - 25 pour que l'image aparaisse au centre du clic et non en bas à droite
            position_smiley_bouche_ferme_Y = pointclic[1] - 25 # - 25 pour que l'image aparaisse au centre du clic et non en bas à droite
        if event.type == MOUSEBUTTONDOWN:
            pointclic = mouse.get_pos()

            if niveau_1.collidepoint(pointclic[0], pointclic[1]) and ecran_accueil == 0:# si on appuie dans le boutton niveau 1 et on est sur la bonne page
                print("Bouton 1 cliqué !")
                niveau = 1
                fin_jeu = 1
                compteur_bulle_programme = 0
                lancement = 1
                ecran_regle = 1
                ecran_gameover = 1
                jeu_marche = 1
                ecran_accueil = 0
                son_jouer = 0
            elif niveau_2.collidepoint(pointclic[0], pointclic[1]) and ecran_accueil == 0 : # si on appuie dans le boutton niveau 2 et on est sur la bonne page
                print("Bouton 2 cliqué !")
                niveau = 2
                fin_jeu = 1
                compteur_bulle_programme = 0
                lancement = 1
                ecran_regle = 1
                ecran_gameover = 1
                jeu_marche = 1
                ecran_accueil = 0
                son_jouer = 0
            if regles.collidepoint(pointclic[0], pointclic[1]) and ecran_accueil == 0 : # si on appuie dans le boutton regle et on est sur la bonne page
                image3 = image.load("image/regles_1.png")
                fenetre.blit(image3, (0, 0))
                ecran_regle = 0
                ecran_gameover = 1
                jeu_marche = 0
                ecran_accueil = 1
                display.flip()
            if regle_3.collidepoint(pointclic[0], pointclic[1]) and ecran_regle == 0 : # si on appuie dans le boutton traingle rouge et on est sur la bonne page
                # permet de changer de page pour les regles
                image5 = image.load("image/regles_1.png")
                fenetre.blit(image5, (0, 0))
                ecran_regle = 0
                ecran_gameover = 1
                jeu_marche = 0
                ecran_accueil = 1
                display.flip()
            if regle_2.collidepoint(pointclic[0], pointclic[1]) and ecran_regle == 0 :# si on appuie dans le boutton traingle rouge et on est sur la bonne page
                # permet de changer de page pour les regles
                image4 = image.load("image/regle2.JPG")
                fenetre.blit(image4, (0, 0))
                ecran_regle = 0
                ecran_gameover = 1
                jeu_marche = 0
                ecran_accueil = 1
                display.flip()
            elif exit_button.collidepoint(pointclic[0], pointclic[1]) and ecran_accueil == 0 : # quit le jeu si on appuie sur exit
                continuer = 0



        if event.type == pygame.KEYDOWN :
            if event.key == K_z :  # Si la touche "z" est enfoncee retour rapide pas indiquer dans le jeu utilise pour les tests et le devellopement
                image2 = image.load("image/game_over.JPG")
                fenetre.blit(image2, (0, 0))
                ecran_regle = 1
                ecran_gameover = 0
                jeu_marche = 0
                ecran_accueil = 1
                display.flip()
            elif event.key == K_e:  # Si la touche "e" est enfoncee retour rapide pas indiquer dans le jeu utilise pour les tests et le devellopement
                image3 = image.load("image/fapture.JPG")
                fenetre.blit(image3, (0, 0))
                ecran_regle = 0
                ecran_gameover = 1
                jeu_marche = 0
                ecran_accueil = 1
                display.flip()
            elif event.key == K_ESCAPE :  # Si la touche "esc" est enfoncée revient au menu
                image1 = image.load("image/tempsnip.png")
                fenetre.blit(image1,(0,0))
                fin_jeu = 0
                ecran_regle = 1
                ecran_gameover = 1
                jeu_marche = 0
                ecran_accueil = 0
                son_fin.stop() # on arrete le sons du jeu
                son_jouer += 1
                if son_jouer == 1 : # lance le son une seul fois par un système qui limite les clics à 1 reçu
                    son.stop()
                    son.play()
                display.flip()
            if event.key==K_c : # verifie si on utile le clavier touche c
                testClavierouSouris = 1
            if event.key==K_s : # verifie si on utile la souris touche s
                testClavierouSouris = 2
            if testClavierouSouris == 1 and event.key==K_LEFT: # si egale à un 1 on est en mode clavier sinon souris
                position_smiley_bouche_ferme_X -= 6 # deplacement du smiley avec le clavier
            if testClavierouSouris == 1 and event.key==K_RIGHT :
                position_smiley_bouche_ferme_X += 6 # deplacement du smiley avec le clavier
            if testClavierouSouris == 1 and event.key==K_UP :
                position_smiley_bouche_ferme_Y -= 6 # deplacement du smiley avec le clavier
            if testClavierouSouris == 1 and event.key==K_DOWN :
                position_smiley_bouche_ferme_Y += 6 # deplacement du smiley avec le clavier

        if event.type == QUIT :
            continuer = 0




     # partie on verifie si on touche la bulle

     # chaqu'un des 4 blocks suivant s'occupent de verifier si on touche une bulle plus petite que nous  /  même logique pour les 4 blocks

    if jeu_marche == 1 and gene_taille_bulle_2 == 1 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_2 > -55 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_2 < 30 :
        if Coordonnee_bulleP_Ordonnee_2 - position_smiley_bouche_ferme_Y > -35 and Coordonnee_bulleP_Ordonnee_2 - position_smiley_bouche_ferme_Y < 40 :
            # on verifie si la bulle est genèrer sa taille et la zone de contact
            # -x sont utiliser pour caluculer si on entre dans la zone de la bulle et non par rapport à un seul point et varie si la bulle est plus grande --> la zone devient plus grande donc plus facile à toucher
            verification_tour_0 = 3
            Coordonnee_bulleP_Ordonnee_2 = 600 # reaparait en dehord de la fenetre puis disparait car trop bas
            score_taille += 3 # rajoute au score quand on mange la bulle
            print(score_taille)
    if jeu_marche == 1 and score_taille > 20 and gene_taille_bulle_2 == 2 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_2 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_2 < 50 :
        if Coordonnee_bulleP_Ordonnee_2 - position_smiley_bouche_ferme_Y > - 60 and Coordonnee_bulleP_Ordonnee_2 - position_smiley_bouche_ferme_Y < 40 :
            # same
            verification_tour_0 = 3
            Coordonnee_bulleP_Ordonnee_2 = 600
            score_taille += 5
            print(score_taille)
    if jeu_marche == 1 and score_taille > 50 and gene_taille_bulle_2 == 3 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_2 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_2 < 80 :
        if Coordonnee_bulleP_Ordonnee_2 - position_smiley_bouche_ferme_Y > - 70 and Coordonnee_bulleP_Ordonnee_2 - position_smiley_bouche_ferme_Y < 40 :
            verification_tour_0 = 3
            Coordonnee_bulleP_Ordonnee_2 = 600
            score_taille += 10
            print(score_taille)


    if jeu_marche == 1 and gene_taille_bulle_3 == 1 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_3 > -55 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_3 < 30 :
        if Coordonnee_bulleP_Ordonnee_3 - position_smiley_bouche_ferme_Y > -35 and Coordonnee_bulleP_Ordonnee_3 - position_smiley_bouche_ferme_Y < 40 :
            verification_tour_1 = 3
            score_taille += 3
            Coordonnee_bulleP_Ordonnee_3 = 1000
            print(score_taille)
    if jeu_marche == 1 and score_taille > 20 and gene_taille_bulle_3 == 2 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_3 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_3 < 50 :
        if Coordonnee_bulleP_Ordonnee_3 - position_smiley_bouche_ferme_Y > - 60 and Coordonnee_bulleP_Ordonnee_3 - position_smiley_bouche_ferme_Y < 40 :
            verification_tour_1 = 3
            score_taille += 5
            print(score_taille)
            Coordonnee_bulleP_Ordonnee_3 = 1000
    if jeu_marche == 1 and score_taille > 50 and gene_taille_bulle_3 == 3 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_3 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_3 < 80 :
        if Coordonnee_bulleP_Ordonnee_3 - position_smiley_bouche_ferme_Y > - 70 and Coordonnee_bulleP_Ordonnee_3 - position_smiley_bouche_ferme_Y < 40 :
            verification_tour_1 = 3
            Coordonnee_bulleP_Ordonnee_3 = 1000
            score_taille += 10
            print(score_taille)


    if jeu_marche == 1 and gene_taille_bulle_4 == 1 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_4 > -55 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_4 < 30 :
        if Coordonnee_bulleP_Ordonnee_4 - position_smiley_bouche_ferme_Y > -35 and Coordonnee_bulleP_Ordonnee_4 - position_smiley_bouche_ferme_Y < 40 :
            verification_tour_2 = 3
            score_taille += 3
            Coordonnee_bulleP_Ordonnee_4 = 600
            print(score_taille)
    if jeu_marche == 1 and score_taille > 20 and gene_taille_bulle_4 == 2 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_4 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_4 < 50 :
        if Coordonnee_bulleP_Ordonnee_4 - position_smiley_bouche_ferme_Y > - 60 and Coordonnee_bulleP_Ordonnee_4 - position_smiley_bouche_ferme_Y < 40 :
            verification_tour_2 = 3
            Coordonnee_bulleP_Ordonnee_4 = 600
            score_taille += 5
            print(score_taille)
    if jeu_marche == 1 and score_taille > 50 and gene_taille_bulle_4 == 3 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_4 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_4 < 80 :
        if Coordonnee_bulleP_Ordonnee_4 - position_smiley_bouche_ferme_Y > - 70 and Coordonnee_bulleP_Ordonnee_4 - position_smiley_bouche_ferme_Y < 40 :
            verification_tour_2 = 3
            Coordonnee_bulleP_Ordonnee_4 = 600
            score_taille += 10
            print(score_taille)


    if jeu_marche == 1 and gene_taille_bulle_5 == 1 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_5 > -55 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_5 < 30 :
        if Coordonnee_bulleP_Ordonnee_5 - position_smiley_bouche_ferme_Y > -35 and Coordonnee_bulleP_Ordonnee_5 - position_smiley_bouche_ferme_Y < 40 :
            verification_tour_3 = 3
            score_taille += 3
            Coordonnee_bulleP_Ordonnee_5 = -600
            print(score_taille)
    if jeu_marche == 1 and score_taille > 20 and gene_taille_bulle_5 == 2 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_5 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_5 < 50 :
        if Coordonnee_bulleP_Ordonnee_5 - position_smiley_bouche_ferme_Y > - 60 and Coordonnee_bulleP_Ordonnee_5 - position_smiley_bouche_ferme_Y < 40 :
            verification_tour_3 = 3
            score_taille += 5
            Coordonnee_bulleP_Ordonnee_5 = -600
            print(score_taille)
    if jeu_marche == 1 and score_taille > 50 and gene_taille_bulle_5 == 3 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_5 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_5 < 80 :
        if Coordonnee_bulleP_Ordonnee_5 - position_smiley_bouche_ferme_Y > - 70 and Coordonnee_bulleP_Ordonnee_5 - position_smiley_bouche_ferme_Y < 40 :
            verification_tour_3 = 3
            score_taille += 10
            Coordonnee_bulleP_Ordonnee_5 = -600
            print(score_taille)

    # bulle de depard invisble
    if jeu_marche == 1 and position_smiley_bouche_ferme_X - Coordonnee_bulleP_Abscisse > -75 and position_smiley_bouche_ferme_X - Coordonnee_bulleP_Abscisse < 50 :
        if Coordonnee_bulleP_Ordonnee - position_smiley_bouche_ferme_Y > -65 and Coordonnee_bulleP_Ordonnee - position_smiley_bouche_ferme_Y < 70 :
            score_taille += 3 # on écrit cette ligne pour cheat code le jeu (placer le smiley en haut à gauche) à suprimer si on veut jouer en version normal
            Coordonnee_bulleP_Ordonnee = 900 # mettre à plus de 600 pour la sortir du jeux
            print(score_taille)





    # score perdue si je touche une bulle plus grande

    # partie on verifie si on touche la bulle

    # chaqu'un des 4 blocks suivant s'occupent de verifier si on touche une bulle plus grande que nous /  même logique pour les 4 blocks

    if jeu_marche == 1 and score_taille < 20 and gene_taille_bulle_2 == 2 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_2 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_2 < 50 :
        if Coordonnee_bulleP_Ordonnee_2 - position_smiley_bouche_ferme_Y > - 60 and Coordonnee_bulleP_Ordonnee_2 - position_smiley_bouche_ferme_Y < 40 :
            # on verifie si la bulle est genèrer sa taille et la zone de contact
            # -x sont utiliser pour caluculer si on entre dans la zone de la bulle et non par rapport à un seul point et varie si la bulle est plus grande --> la zone devient plus grande donc plus facile à toucher
            score_taille -= 5 #on perd des points si on touche une bulle plus grande
            Coordonnee_bulleP_Ordonnee_2 = 600 # reaparait en dehord de la fenetre puis disparait car trop bas
            degat_affiche = 1
            print(score_taille)
    if jeu_marche == 1 and score_taille < 50 and gene_taille_bulle_2 == 3 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_2 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_2 < 80 :
        if Coordonnee_bulleP_Ordonnee_2 - position_smiley_bouche_ferme_Y > - 70 and Coordonnee_bulleP_Ordonnee_2 - position_smiley_bouche_ferme_Y < 40 :
            score_taille -= 10
            Coordonnee_bulleP_Ordonnee_2 = 600
            degat_affiche = 1
            print(score_taille)

    if jeu_marche == 1 and score_taille < 20 and gene_taille_bulle_3 == 2 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_3 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_3 < 50 :
        if Coordonnee_bulleP_Ordonnee_3 - position_smiley_bouche_ferme_Y > - 60 and Coordonnee_bulleP_Ordonnee_3 - position_smiley_bouche_ferme_Y < 40 :
            score_taille -= 5
            Coordonnee_bulleP_Ordonnee_3 = 600
            degat_affiche = 1
            print(score_taille)
    if jeu_marche == 1 and score_taille < 50 and gene_taille_bulle_3 == 3 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_3 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_3 < 80 :
        if Coordonnee_bulleP_Ordonnee_3 - position_smiley_bouche_ferme_Y > - 70 and Coordonnee_bulleP_Ordonnee_3 - position_smiley_bouche_ferme_Y < 40 :
            score_taille -= 10
            Coordonnee_bulleP_Ordonnee_3 = 600
            degat_affiche = 1
            print(score_taille)

    if jeu_marche == 1 and score_taille < 20 and gene_taille_bulle_4 == 2 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_4 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_4 < 50 :
        if Coordonnee_bulleP_Ordonnee_4 - position_smiley_bouche_ferme_Y > - 60 and Coordonnee_bulleP_Ordonnee_4 - position_smiley_bouche_ferme_Y < 40 :
            score_taille -= 5
            Coordonnee_bulleP_Ordonnee_4 = 600
            degat_affiche = 1
            print(score_taille)
    if jeu_marche == 1 and score_taille < 50 and gene_taille_bulle_4 == 3 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_4 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_4 < 80 :
        if Coordonnee_bulleP_Ordonnee_4 - position_smiley_bouche_ferme_Y > - 70 and Coordonnee_bulleP_Ordonnee_4 - position_smiley_bouche_ferme_Y < 40 :
            score_taille -= 10
            Coordonnee_bulleP_Ordonnee_4 = 600
            degat_affiche = 1
            print(score_taille)

    if jeu_marche == 1 and score_taille < 20 and gene_taille_bulle_5 == 2 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_5 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_5 < 50 :
        if Coordonnee_bulleP_Ordonnee_5 - position_smiley_bouche_ferme_Y > - 60 and Coordonnee_bulleP_Ordonnee_5 - position_smiley_bouche_ferme_Y < 40 :
            score_taille -= 5
            Coordonnee_bulleP_Ordonnee_5 = 600
            degat_affiche = 1
            print(score_taille)
    if jeu_marche == 1 and score_taille < 50 and gene_taille_bulle_5 == 3 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_5 > -50 and position_smiley_bouche_ferme_X - Cordonnee_bulleP_Abcisse_5 < 80 :
        if Coordonnee_bulleP_Ordonnee_5 - position_smiley_bouche_ferme_Y > - 70 and Coordonnee_bulleP_Ordonnee_5 - position_smiley_bouche_ferme_Y < 40 :
            score_taille -= 10
            Coordonnee_bulleP_Ordonnee_5 = 600
            degat_affiche = 1
            print(score_taille)



    # on affiche un smiley plus grand ou plus petit en fonction du score
    if jeu_marche == 1 and score_taille < 20: # afficher en taille 1 (min)
        image_smiley_bouche_ouvert = image.load("image/smiley_bouche_ouverte2.png").convert_alpha()
        image_smiley_bouche_ferme = image.load("image/smiley boucche ferme qui sourit2.png").convert_alpha()

    if jeu_marche == 1 and score_taille > 20  and score_taille < 50 : # afficher en taille 2
        image_smiley_bouche_ouvert = image.load("image/smiley_bouche_ouverte2_2.png").convert_alpha()
        image_smiley_bouche_ferme = image.load("image/smiley boucche ferme qui sourit2_2.png").convert_alpha()

    if jeu_marche == 1 and score_taille > 50 : # afficher en taille 3 (max)
        image_smiley_bouche_ouvert = image.load("image/smiley_bouche_ouverte2_3.png").convert_alpha()
        image_smiley_bouche_ferme = image.load("image/smiley boucche ferme qui sourit2_3.png").convert_alpha()





pygame.quit()

