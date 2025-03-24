from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils.safestring import mark_safe
from django.db import connections
from MySQL.models import Stanowisko as StanowiskoMySQL, Pracownik as PracownikMySQL, Produkt as ProduktMySQL, Sprzedaz as SprzedazMySQL
from django.db import transaction
import time
import psutil
import os
import csv
import threading
from django.db.models import Count, Sum
from django.http import JsonResponse
from faker import Faker