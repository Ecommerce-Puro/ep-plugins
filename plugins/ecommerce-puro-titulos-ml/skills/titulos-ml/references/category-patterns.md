# Title Patterns by Category — Mercado Livre
**Updated: May 2026**

## How to Use This Guide

Identify the product category and apply the matching pattern. Each pattern follows PMME (Product + Brand + Model + Spec), adapted to the most relevant attributes for that category.

**Universal rule**: 60-character limit, most important keywords first.

**Brand inclusion**: the `[Brand]` slot in every pattern below is **conditional** — include only when the brand is nationally known AND drives the buyer's decision (per `title-optimization-guide.md` Section 2 Brand Inclusion Rule). For unknown/generic brands, drop `[Brand]` and use the freed characters for stronger keywords or specs.

When the Internal Research Pipeline returns the ranked Strongest Keywords (per `keyword-extraction.md`), use the **High-strength signals** line under each category to know which token archetypes typically dominate the ranking for that category — these should be prioritized in the spec slots.

---

## 1. Electronics / Smartphones

**Pattern**: `[Product Type] [Brand] [Model] [Storage] [Connectivity] [Screen]`

**Priority specs**: storage, screen size, connectivity (5G/4G), RAM

**High-strength signals**: storage capacity (GB/TB), screen size (polegadas), connectivity (5G, Wi-Fi), processor family, RAM amount

| Example | Chars |
|---------|-------|
| Smartphone Samsung Galaxy S23 Ultra 256GB 5G Tela 6.8 | 54 |
| Notebook Dell Inspiron 15 Core i7 16GB RAM 512GB SSD | 53 |
| Tablet Apple iPad Air 5 256GB Wi-Fi Tela 10.9 | 47 |
| Smart TV LG 55 4K UHD NanoCell AI ThinQ 2024 | 46 |

## 2. Fashion / Footwear

**Pattern**: `[Product Type] [Brand] [Line/Style] [Gender] [Key Attribute]`

**Priority specs**: gender (Masculino/Feminino), style/cut, material

**High-strength signals**: gender, style/line ("Air Max", "Essentials"), material (couro, algodão), silhouette (slim, oversized)

**Special rules**:
- Color and size go in the variation system, NOT the title (unless the listing has a single variation)
- Gender is required — always include
- ML has a gender-neutral section — adjust accordingly

| Example | Chars |
|---------|-------|
| Tenis Nike Revolution 6 Next Nature Masculino | 47 |
| Camiseta Adidas Essentials 3 Listras Feminina | 47 |
| Calca Jeans Levis 501 Original Fit Masculina | 46 |
| Bolsa Arezzo Tote Couro Legitimo Feminina | 42 |

## 3. Auto Parts / Automotive

**Pattern**: `[Part Name] [Brand] [Compatible Vehicle] [Year]`

**Priority specs**: vehicle compatibility, year / year range

**High-strength signals**: vehicle model (Civic, Gol, Corolla), part variant (NGK, Bosch), engine spec (1.0, 1.8), year range

**Special rules**:
- ML has a dedicated compatibility field for auto parts — use it instead of filling the title
- Use "para [vehicle]" or "compatível com [vehicle]" only when the field cannot accommodate

| Example | Chars |
|---------|-------|
| Pastilha Freio Bosch para Honda Civic 2016-2023 | 49 |
| Filtro Oleo Mann para VW Gol 1.0 2014-2024 | 45 |
| Amortecedor Monroe para Fiat Uno 2010-2022 | 44 |
| Lampada Farol Philips H7 LED para Corolla | 42 |

## 4. Home & Garden / Appliances

**Pattern**: `[Product] [Brand] [Capacity/Power] [Main Feature]`

**Priority specs**: capacity (liters, watts), key technology, finish

**High-strength signals**: capacity (litros, watts, pés), key technology (Frost Free, Inverter), finish (Inox, Preto)

| Example | Chars |
|---------|-------|
| Geladeira Brastemp 375L Frost Free Duplex Inox | 48 |
| Aspirador Robo Xiaomi S10 2700Pa LDS Navegacao | 48 |
| Panela Pressao Tramontina 7L Aluminio Polido | 46 |
| Ventilador Arno Turbo Force 40cm 6 Pas Preto | 46 |

## 5. Computing / Peripherals

**Pattern**: `[Product Type] [Brand] [Model] [Main Spec] [Connectivity]`

**Priority specs**: resolution, speed, connectivity (USB/Bluetooth/Wi-Fi)

**High-strength signals**: resolution (4K, QHD), DPI for mice, switch type for keyboards, connectivity, panel type (IPS)

| Example | Chars |
|---------|-------|
| Mouse Gamer Logitech G502 Hero 25600dpi USB | 45 |
| Teclado Mecanico Redragon Kumara RGB Switch Red | 49 |
| Monitor LG 27 4K IPS UltraFine USB-C HDR10 | 45 |
| Impressora HP Smart Tank 580 Wi-Fi Multifuncional | 51 |

## 6. Beauty and Health

**Pattern**: `[Product] [Brand] [Line] [Quantity/Dosage]`

**High-strength signals**: line/scent name, volume (ml), dosage (mg), active ingredient

**Special rules**:
- ANVISA-regulated products carry extra title restrictions
- Avoid therapeutic claims
- Format: brand + product name + quantity/dosage

| Example | Chars |
|---------|-------|
| Perfume Dior Sauvage Eau de Toilette 100ml | 43 |
| Serum Facial La Roche-Posay Hyalu B5 30ml | 42 |
| Kit 6 Cuecas Boxer Algodao Masculinas Sortidas | 48 |
| Vitamina C Catarinense 1000mg 30 Comprimidos | 46 |

## 7. Toys and Games

**Pattern**: `[Product] [Brand/Franchise] [Model/Character] [Detail]`

**Priority specs**: age range (if relevant), franchise/character, piece count

**High-strength signals**: franchise (Lego, Barbie), set/model number, piece count, age range

| Example | Chars |
|---------|-------|
| Lego Star Wars Millennium Falcon 75375 1351 Pcs | 49 |
| Boneca Barbie Fashionista Cadeirante 2024 | 43 |
| Quebra-Cabeca Grow 500 Pecas Paisagem Europa | 47 |

## 8. Sports and Fitness

**Pattern**: `[Product] [Brand] [Model/Type] [Spec] [Gender]`

**High-strength signals**: discipline (musculação, ciclismo), weight (kg), wheel/frame size, speed range

| Example | Chars |
|---------|-------|
| Bicicleta Caloi Elite Carbon 29 Shimano 12v | 46 |
| Halter Musculacao Par 10kg Emborrachado Preto | 47 |
| Esteira Eletrica Movement R5 16km/h Bivolt | 45 |

---

## Quick Per-Category Checklist

Before finalizing any title, verify:

- [ ] Follows the category PMME pattern?
- [ ] 60 characters or fewer?
- [ ] Main keyword in position 1-2?
- [ ] Brand included only if nationally known AND drives buyer decision (otherwise omitted)?
- [ ] No prohibited words?
- [ ] Color/size in the variation system (not the title)?
- [ ] Most relevant differentiating specs included?
- [ ] At least one High-strength signal from this category present?
- [ ] Natural reading (no keyword stuffing)?
