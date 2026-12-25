import AppIntents
import SwiftUI
import UIKit
import WidgetKit

// Widget « Histoire du jour ». Il lit widget.json et les couvertures sur le site : il change chaque jour
// même si l'app n'est pas ouverte, et suit les corrections sans mise à jour par l'App Store.

private let site = "https://opsis-alpha.vercel.app/widget/"
private let encre = Color(red: 9 / 255, green: 9 / 255, blue: 10 / 255)
private let os = Color(red: 237 / 255, green: 230 / 255, blue: 218 / 255)
private let etiquette = Color(red: 210 / 255, green: 35 / 255, blue: 44 / 255)
private let rouge = Color(red: 240 / 255, green: 74 / 255, blue: 80 / 255)

// MARK: - Données

struct Histoire {
    let id: String
    let titre: String
    let minutes: Int
    let empreinte: String
    let faces: String
    let synopsis: String
    /// dégradé de la quatrième de couverture, et texte foncé si la couverture est claire
    let haut: Color
    let bas: Color
    let clair: Bool
}

private func couleur(_ v: Any?) -> Color? {
    guard let t = v as? String, t.count == 7, let n = Int(t.dropFirst(), radix: 16) else { return nil }
    return Color(red: Double(n >> 16 & 255) / 255, green: Double(n >> 8 & 255) / 255, blue: Double(n & 255) / 255)
}

struct Calendrier {
    let debut: Date
    let jours: [String]
    let histoires: [String: Histoire]

    static let grille: Calendar = {
        var c = Calendar(identifier: .gregorian)
        c.timeZone = .current
        return c
    }()

    init?(_ data: Data) {
        guard let o = try? JSONSerialization.jsonObject(with: data) as? [String: Any],
              let from = o["from"] as? String,
              let days = o["days"] as? [String], !days.isEmpty,
              let s = o["s"] as? [String: [Any]] else { return nil }
        let p = from.split(separator: "-").compactMap { Int($0) }
        guard p.count == 3,
              let d = Calendrier.grille.date(from: DateComponents(year: p[0], month: p[1], day: p[2])) else { return nil }
        var h: [String: Histoire] = [:]
        for (id, v) in s {
            guard v.count >= 3, let t = v[0] as? String, let m = v[1] as? Int, let e = v[2] as? String else { continue }
            let col = v.count > 5 ? v[5] as? [Any] : nil
            h[id] = Histoire(id: id, titre: t, minutes: m, empreinte: e,
                            faces: v.count > 3 ? (v[3] as? String ?? "") : "", synopsis: v.count > 4 ? (v[4] as? String ?? "") : "",
                             haut: couleur(col?.first) ?? encre, bas: couleur(col?.dropFirst().first) ?? encre, clair: (col?.last as? Int) == 1)
        }
        debut = d
        jours = days
        histoires = h
    }

    func histoire(le date: Date) -> Histoire? {
        let c = Calendrier.grille
        guard let n = c.dateComponents([.day], from: c.startOfDay(for: debut), to: c.startOfDay(for: date)).day else { return nil }
        let i = ((n % jours.count) + jours.count) % jours.count
        return histoires[jours[i]]
    }
}

enum Magasin {
    static var dossier: URL {
        let d = FileManager.default.urls(for: .cachesDirectory, in: .userDomainMask)[0].appendingPathComponent("widget", isDirectory: true)
        try? FileManager.default.createDirectory(at: d, withIntermediateDirectories: true)
        return d
    }

    static let session: URLSession = {
        let c = URLSessionConfiguration.ephemeral
        c.timeoutIntervalForRequest = 8
        c.timeoutIntervalForResource = 15
        return URLSession(configuration: c)
    }()

    static func telecharger(_ nom: String) async -> Data? {
        guard let u = URL(string: site + nom) else { return nil }
        var r = URLRequest(url: u)
        r.cachePolicy = .reloadIgnoringLocalCacheData
        guard let (d, rep) = try? await session.data(for: r), (rep as? HTTPURLResponse)?.statusCode == 200 else { return nil }
        return d
    }

    /// 1) le site ; 2) la dernière version reçue ; 3) celle livrée avec l'app
    static func calendrier() async -> Calendrier? {
        let f = dossier.appendingPathComponent("widget.json")
        if let d = await telecharger("widget.json"), let c = Calendrier(d) {
            try? d.write(to: f, options: .atomic)
            return c
        }
        return local()
    }

    static func local() -> Calendrier? {
        if let d = try? Data(contentsOf: dossier.appendingPathComponent("widget.json")), let c = Calendrier(d) { return c }
        if let u = Bundle.main.url(forResource: "widget", withExtension: "json"), let d = try? Data(contentsOf: u) { return Calendrier(d) }
        return nil
    }

    /// réponse immédiate si le calendrier a été vérifié il y a moins de 30 minutes (retourner la carte ne doit jamais attendre le réseau)
    static func calendrierRapide() async -> Calendrier? {
        let f = dossier.appendingPathComponent("widget.json").path
        if let d = (try? FileManager.default.attributesOfItem(atPath: f))?[.modificationDate] as? Date, Date().timeIntervalSince(d) < 1800 { return local() }
        return await calendrier()
    }

    static func image(_ h: Histoire) async -> UIImage? {
        await fichier("\(h.id)-\(h.empreinte).jpg")
    }

    static func faces(_ h: Histoire) async -> (UIImage?, UIImage?) {
        guard !h.faces.isEmpty else { return (nil, nil) }
        return (await fichier("c-\(h.id)-\(h.faces)-a.webp"), await fichier("c-\(h.id)-\(h.faces)-b.webp"))
    }

    static func fichier(_ nom: String) async -> UIImage? {
        let f = dossier.appendingPathComponent(nom)
        if let d = try? Data(contentsOf: f), let i = UIImage(data: d) { return i }
        guard let d = await telecharger(nom), let i = UIImage(data: d) else { return nil }
        try? d.write(to: f, options: .atomic)
        return i
    }

    /// retire les images qui ne servent plus depuis quelques jours (les widgets partagent le même dossier)
    static func menage(_ utiles: Set<String>) {
        let fm = FileManager.default
        for n in (try? fm.contentsOfDirectory(atPath: dossier.path)) ?? [] where !n.hasSuffix(".json") && !utiles.contains(n) {
            let f = dossier.appendingPathComponent(n)
            let d = (try? fm.attributesOfItem(atPath: f.path))?[.modificationDate] as? Date
            if let d = d, Date().timeIntervalSince(d) > 5 * 86400 { try? fm.removeItem(at: f) }
        }
    }
}

// MARK: - Calendrier d'affichage

struct Entree: TimelineEntry {
    let date: Date
    let histoire: Histoire?
    let image: UIImage?
}

struct Fournisseur: TimelineProvider {
    /// le format moyen montre la vraie couverture, avec son titre et sa durée ; les autres, le dessin seul
    private func visuel(_ h: Histoire, _ c: Context) async -> UIImage? {
        guard c.family == .systemMedium, !h.faces.isEmpty else { return await Magasin.image(h) }
        let i = await Magasin.fichier("c-\(h.id)-\(h.faces)-a.webp")
        return i?.preparingThumbnail(of: CGSize(width: 372, height: 558)) ?? i
    }

    func placeholder(in context: Context) -> Entree {
        Entree(date: Date(), histoire: Magasin.local()?.histoire(le: Date()), image: nil)
    }

    func getSnapshot(in context: Context, completion: @escaping (Entree) -> Void) {
        Task {
            let c = await Magasin.calendrierRapide()
            let h = c?.histoire(le: Date())
            var i: UIImage?
            if let h = h { i = await visuel(h, context) }
            completion(Entree(date: Date(), histoire: h, image: i))
        }
    }

    /// aujourd'hui, demain et après-demain sont préparés d'avance : le changement se fait à minuit, même sans réseau
    func getTimeline(in context: Context, completion: @escaping (Timeline<Entree>) -> Void) {
        Task {
            let c = await Magasin.calendrierRapide()
            let g = Calendrier.grille
            let maintenant = Date()
            var entrees: [Entree] = []
            var noms = Set<String>()
            var complet = c != nil
            for k in 0..<3 {
                guard let jour = g.date(byAdding: .day, value: k, to: g.startOfDay(for: maintenant)) else { continue }
                let h = c?.histoire(le: jour)
                var i: UIImage?
                if let h = h {
                    i = await visuel(h, context)
                    noms.insert(context.family == .systemMedium ? "c-\(h.id)-\(h.faces)-a.webp" : "\(h.id)-\(h.empreinte).jpg")
                    if i == nil { complet = false }
                }
                entrees.append(Entree(date: k == 0 ? maintenant : jour, histoire: h, image: i))
            }
            if complet { Magasin.menage(noms) }
            // nouvelle vérification : dans 6 h, ou 30 min s'il manque quelque chose
            let suite = maintenant.addingTimeInterval(complet ? 6 * 3600 : 1800)
            completion(Timeline(entries: entrees, policy: .after(suite)))
        }
    }
}

// MARK: - Dessin

private func titre(_ taille: CGFloat) -> Font { .custom("OPSISTitre-Black", fixedSize: taille) }
private func texte(_ taille: CGFloat) -> Font { .custom("OPSISTexte-Bold", fixedSize: taille) }
private func lecture(_ taille: CGFloat) -> Font { .custom("OPSISLecture-Regular", fixedSize: taille) }

struct Couverture: View {
    let image: UIImage?

    var body: some View {
        GeometryReader { g in
            Group {
                if let i = image {
                    if #available(iOS 18.0, *) {
                        Image(uiImage: i).resizable().widgetAccentedRenderingMode(.fullColor).scaledToFill()
                    } else {
                        Image(uiImage: i).resizable().scaledToFill()
                    }
                } else {
                    LinearGradient(colors: [Color(red: 0.32, green: 0.05, blue: 0.07), encre], startPoint: .top, endPoint: .bottom)
                }
            }
            .frame(width: g.size.width, height: g.size.height)
            .clipped()
        }
    }
}

struct VueWidget: View {
    @Environment(\.widgetFamily) private var famille
    let e: Entree

    private var nom: String { (e.histoire?.titre ?? "Votre histoire du jour").uppercased(with: Locale(identifier: "fr_FR")) }
    private var duree: String { e.histoire.map { "\($0.minutes) min" } ?? "" }
    private var parole: String { "Histoire du jour : \(e.histoire?.titre ?? "OPSIS")\(e.histoire.map { ", \($0.minutes) minutes. " + (famille == .systemMedium ? $0.synopsis : "") } ?? "")" }

    var body: some View {
        contenu
            .widgetURL(URL(string: e.histoire.map { "opsis://histoire/\($0.id)" } ?? "opsis://jour"))
            .accessibilityElement(children: .ignore)
            .accessibilityLabel(parole)
    }

    @ViewBuilder private var contenu: some View {
        switch famille {
        case .accessoryRectangular: verrou.fondOpsis(Color.clear)
        case .systemMedium: moyen.fondOpsis(LinearGradient(colors: [e.histoire?.haut ?? encre, e.histoire?.bas ?? encre], startPoint: .top, endPoint: .bottom))
        case .systemLarge: affiche(38, 12, 18).fondOpsis(encre)
        default: affiche(21, 9, 13).fondOpsis(encre)
        }
    }

    /// petit et grand : la couverture en plein, comme une affiche
    private func affiche(_ t: CGFloat, _ p: CGFloat, _ marge: CGFloat) -> some View {
        ZStack(alignment: .bottomLeading) {
            Couverture(image: e.image)
            LinearGradient(stops: [.init(color: encre.opacity(0), location: 0.2), .init(color: encre.opacity(0.7), location: 0.62), .init(color: encre.opacity(0.95), location: 1)], startPoint: .top, endPoint: .bottom)
            VStack(alignment: .leading, spacing: p * 0.45) {
                HStack {
                    Spacer()
                    Text(duree.uppercased()).font(texte(p)).foregroundColor(os)
                        .padding(.horizontal, p * 0.7).padding(.vertical, p * 0.3)
                        .background(Capsule().fill(encre.opacity(0.6)))
                        .opacity(duree.isEmpty ? 0 : 1)
                }
                Spacer(minLength: 0)
                Text("HISTOIRE DU JOUR").font(texte(p * 0.92)).kerning(0.5).foregroundColor(os).lineLimit(1)
                    .padding(.horizontal, p * 0.6).padding(.vertical, p * 0.28)
                    .background(RoundedRectangle(cornerRadius: p * 0.35).fill(etiquette))
                Text(nom).font(titre(t)).foregroundColor(os).lineLimit(3).minimumScaleFactor(0.7)
                    .fixedSize(horizontal: false, vertical: false)
            }
            .padding(marge)
        }
    }

    /// large : la vraie couverture (titre et durée dessus) et le début du synopsis à côté, sur les couleurs de la quatrième
    private var moyen: some View {
        let encreTexte = e.histoire?.clair == true ? Color(red: 20 / 255, green: 18 / 255, blue: 16 / 255) : os
        return GeometryReader { g in
            let h = max(1, g.size.height - 16)
            HStack(spacing: 13) {
                Couverture(image: e.image).frame(width: h * 2 / 3, height: h)
                    .clipShape(RoundedRectangle(cornerRadius: 15, style: .continuous))
                    .shadow(color: .black.opacity(0.35), radius: 5, y: 2)
                VStack(alignment: .leading, spacing: 4) {
                    Text("HISTOIRE DU JOUR").font(texte(9.5)).kerning(0.6).foregroundColor(encreTexte.opacity(0.75)).lineLimit(1)
                    Text(e.histoire?.synopsis ?? e.histoire?.titre ?? "Votre histoire du jour").font(lecture(17)).lineSpacing(1.5).foregroundColor(encreTexte)
                        // 7 lignes au plus, jamais sous 13,6 pt : au-delà, « … »
                        .lineLimit(7).truncationMode(.tail).minimumScaleFactor(0.8)
                        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)
                }
                .padding(.vertical, 5)
            }
            .padding(.leading, 8).padding(.trailing, 14).padding(.vertical, 8)
        }
    }

    /// écran verrouillé
    private var verrou: some View {
        VStack(alignment: .leading, spacing: 1) {
            Text("OPSIS · \(duree)").font(texte(11)).opacity(0.75).lineLimit(1)
            Text(nom).font(titre(17)).lineLimit(2).minimumScaleFactor(0.75)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .leading)
    }
}

private extension View {
    @ViewBuilder func fondOpsis<F: ShapeStyle & View>(_ c: F) -> some View {
        if #available(iOS 17.0, *) {
            containerBackground(c, for: .widget)
        } else {
            background(c)
        }
    }
}

struct OpsisWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "OpsisHistoireDuJour", provider: Fournisseur()) { VueWidget(e: $0) }
            .configurationDisplayName("Histoire du jour")
            .description("L'histoire vraie du jour : la couverture et le résumé. Touchez pour la lire.")
            .supportedFamilies([.systemSmall, .systemMedium, .systemLarge, .accessoryRectangular])
            .contentMarginsDisabled()
    }
}

// MARK: - Mini-cover qui se retourne

/// Mémoire de la carte : retournée pour telle histoire, jusqu'à telle heure. Elle revient seule sur la couverture.
enum Carte {
    static let duree: TimeInterval = 180
    /// une mémoire par taille : deux mini-covers posées ensemble se retournent chacune de leur côté
    private static func cle(_ f: String) -> String { "carte-" + f }

    static func finRetournee(_ id: String, _ f: String) -> Date? {
        guard let v = UserDefaults.standard.dictionary(forKey: cle(f)), v["id"] as? String == id, let t = v["t"] as? Double else { return nil }
        let fin = Date(timeIntervalSince1970: t).addingTimeInterval(duree)
        return fin > Date() ? fin : nil
    }

    static func toucheeLe(_ f: String) -> Date { Date(timeIntervalSince1970: UserDefaults.standard.double(forKey: cle(f) + "-le")) }

    /// l'ordre est explicite : toucher deux fois de suite ne retourne pas la carte deux fois
    static func montrer(dos: Bool, _ id: String, _ f: String) {
        let d = UserDefaults.standard
        d.set(Date().timeIntervalSince1970, forKey: cle(f) + "-le")
        if dos {
            UserDefaults.standard.set(["id": id, "t": Date().timeIntervalSince1970], forKey: cle(f))
        } else {
            UserDefaults.standard.removeObject(forKey: cle(f))
        }
    }
}

struct Retourner: AppIntent {
    static var title: LocalizedStringResource = "Retourner la couverture"
    static var isDiscoverable: Bool = false

    @Parameter(title: "Histoire") var id: String
    @Parameter(title: "Taille") var taille: String
    @Parameter(title: "Dos") var dos: Bool

    init() {}
    init(id: String, taille: String, dos: Bool) {
        self.id = id
        self.taille = taille
        self.dos = dos
    }

    func perform() async throws -> some IntentResult {
        Carte.montrer(dos: dos, id, taille)
        return .result()
    }
}

struct EntreeCarte: TimelineEntry {
    let date: Date
    let histoire: Histoire?
    let avant: UIImage?
    let dos: UIImage?
    let retournee: Bool
    /// image fixe de la bonne face, posée à la fin du mouvement : iOS peut figer une rotation en route, ce remplacement la termine toujours
    var posee = false
}

struct FournisseurCarte: TimelineProvider {
    /// les images pèsent selon la taille du widget : un widget n'a que 30 Mo de mémoire
    private func reduire(_ i: UIImage?, _ c: Context) -> UIImage? {
        guard let i = i, c.family == .systemSmall else { return i }
        return i.preparingThumbnail(of: CGSize(width: 340, height: 510)) ?? i
    }

    func placeholder(in context: Context) -> EntreeCarte {
        EntreeCarte(date: Date(), histoire: Magasin.local()?.histoire(le: Date()), avant: nil, dos: nil, retournee: false)
    }

    func getSnapshot(in context: Context, completion: @escaping (EntreeCarte) -> Void) {
        Task {
            let h = await Magasin.calendrierRapide()?.histoire(le: Date())
            var f: (UIImage?, UIImage?) = (nil, nil)
            if let h = h { f = await Magasin.faces(h) }
            completion(EntreeCarte(date: Date(), histoire: h, avant: reduire(f.0, context), dos: reduire(f.1, context), retournee: false))
        }
    }

    func getTimeline(in context: Context, completion: @escaping (Timeline<EntreeCarte>) -> Void) {
        Task {
            let c = await Magasin.calendrierRapide()
            let g = Calendrier.grille
            let maintenant = Date()
            var entrees: [EntreeCarte] = []
            var noms = Set<String>()
            var complet = c != nil
            for k in 0..<2 {
                guard let jour = g.date(byAdding: .day, value: k, to: g.startOfDay(for: maintenant)) else { continue }
                let h = c?.histoire(le: jour)
                var f: (UIImage?, UIImage?) = (nil, nil)
                if let h = h {
                    f = await Magasin.faces(h)
                    noms.insert("c-\(h.id)-\(h.faces)-a.webp")
                    noms.insert("c-\(h.id)-\(h.faces)-b.webp")
                    if f.0 == nil || f.1 == nil { complet = false }
                }
                let a = reduire(f.0, context), d = reduire(f.1, context)
                let taille = context.family == .systemSmall ? "petit" : "grand"
                let fin = k == 0 && h != nil ? Carte.finRetournee(h!.id, taille) : nil
                let touchee = k == 0 && maintenant.timeIntervalSince(Carte.toucheeLe(taille)) < 5
                entrees.append(EntreeCarte(date: k == 0 ? maintenant : jour, histoire: h, avant: a, dos: d, retournee: fin != nil, posee: !touchee))
                if touchee {
                    entrees.append(EntreeCarte(date: maintenant.addingTimeInterval(1.1), histoire: h, avant: a, dos: d, retournee: fin != nil, posee: true))
                }
                if let fin = fin, let demain = g.date(byAdding: .day, value: 1, to: g.startOfDay(for: maintenant)), fin < demain {
                    entrees.append(EntreeCarte(date: fin, histoire: h, avant: a, dos: d, retournee: false))
                    entrees.append(EntreeCarte(date: fin.addingTimeInterval(1.1), histoire: h, avant: a, dos: d, retournee: false, posee: true))
                }
            }
            if complet { Magasin.menage(noms) }
            completion(Timeline(entries: entrees, policy: .after(maintenant.addingTimeInterval(complet ? 6 * 3600 : 1800))))
        }
    }
}

struct VueCarte: View {
    @Environment(\.widgetFamily) private var famille
    let e: EntreeCarte

    private var petit: Bool { famille == .systemSmall }
    private var parole: String { "\(e.histoire?.titre ?? "Histoire du jour"), \(e.histoire?.minutes ?? 0) minutes" }

    var body: some View {
        GeometryReader { g in
            let marge: CGFloat = petit ? 7 : 14
            let h = max(1, g.size.height - marge * 2)
            let l = min(h * 2 / 3, g.size.width - marge * 2)
            ZStack {
                fond.frame(width: g.size.width, height: g.size.height)
                // même durée que dans l'app (0,95 s) : la couverture part, puis la quatrième arrive
                face(dos(l, h)).rotation3DEffect(.degrees(e.retournee ? 0 : -90), axis: (x: 0, y: 1, z: 0), perspective: 0.45)
                    .animation(e.retournee ? .easeOut(duration: 0.55).delay(0.34) : .easeIn(duration: 0.34), value: e.retournee)
                face(avant(l, h)).rotation3DEffect(.degrees(e.retournee ? 90 : 0), axis: (x: 0, y: 1, z: 0), perspective: 0.45)
                    .animation(e.retournee ? .easeIn(duration: 0.34) : .easeOut(duration: 0.55).delay(0.34), value: e.retournee)
                if e.posee {
                    if e.retournee { face(dos(l, h)).transition(.identity) } else { face(avant(l, h)).transition(.identity) }
                }
                zones(l, h)
            }
            .frame(width: g.size.width, height: g.size.height)
        }
        .widgetURL(URL(string: e.histoire.map { "opsis://histoire/\($0.id)" } ?? "opsis://jour"))
        .fondOpsis(encre)
    }

    private func face<V: View>(_ v: V) -> some View {
        v.clipShape(RoundedRectangle(cornerRadius: petit ? 9 : 12, style: .continuous))
            .shadow(color: .black.opacity(0.45), radius: 8, y: 4)
            .accessibilityHidden(true)
    }

    /// la couverture elle-même, floue et assombrie, derrière la carte
    @ViewBuilder private var fond: some View {
        if let i = e.avant {
            Couverture(image: i).scaleEffect(1.25).blur(radius: 22).overlay(encre.opacity(0.62)).clipped()
        } else {
            encre
        }
    }

    @ViewBuilder private func avant(_ l: CGFloat, _ h: CGFloat) -> some View {
        if e.avant != nil {
            Couverture(image: e.avant).frame(width: l, height: h)
        } else {
            ZStack(alignment: .bottomLeading) {
                Couverture(image: nil)
                Text((e.histoire?.titre ?? "").uppercased(with: Locale(identifier: "fr_FR"))).font(titre(petit ? 17 : 32)).foregroundColor(os).minimumScaleFactor(0.6).padding(petit ? 8 : 14)
            }
            .frame(width: l, height: h)
        }
    }

    /// grand format : la vraie quatrième de couverture ; petit format : tout le carré, pour que le synopsis reste lisible
    @ViewBuilder private func dos(_ l: CGFloat, _ h: CGFloat) -> some View {
        if !petit, e.dos != nil {
            Couverture(image: e.dos).frame(width: l, height: h)
        } else {
            ZStack {
                Couverture(image: e.dos).blur(radius: 30).overlay(encre.opacity(0.45))
                VStack(alignment: .leading, spacing: petit ? 4 : 10) {
                    Text(e.histoire?.synopsis ?? "").font(.system(size: petit ? 10.5 : 16, design: .serif)).foregroundColor(os).minimumScaleFactor(0.9)
                        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading)
                    HStack {
                        Text("Lire").font(texte(petit ? 11 : 15)).foregroundColor(os).padding(.horizontal, petit ? 12 : 20).padding(.vertical, petit ? 5 : 8)
                            .background(RoundedRectangle(cornerRadius: 7).fill(etiquette))
                        Spacer()
                        Image(systemName: "arrow.counterclockwise").font(.system(size: petit ? 11 : 15, weight: .bold)).foregroundColor(os)
                            .frame(width: petit ? 24 : 34, height: petit ? 24 : 34).background(Circle().fill(encre.opacity(0.5)))
                    }
                }
                .padding(petit ? 11 : 16)
            }
            .frame(width: petit ? h : l, height: h)
        }
    }

    /// de face : toute la carte se retourne ; de dos : la flèche la remet, tout le reste ouvre l'histoire
    @ViewBuilder private func zones(_ l: CGFloat, _ h: CGFloat) -> some View {
        if #available(iOS 17.0, *), let id = e.histoire?.id {
            if e.retournee {
                Button(intent: Retourner(id: id, taille: petit ? "petit" : "grand", dos: !e.retournee)) { Color.white.opacity(0.001).frame(width: petit ? 46 : 64, height: petit ? 44 : 64) }
                    .buttonStyle(.plain)
                    .accessibilityLabel("Revoir la couverture")
                    .frame(width: petit ? h : l, height: h, alignment: .bottomTrailing)
                    .accessibilityElement(children: .contain)
            } else {
                Button(intent: Retourner(id: id, taille: petit ? "petit" : "grand", dos: !e.retournee)) { Color.white.opacity(0.001).frame(maxWidth: .infinity, maxHeight: .infinity) }
                    .buttonStyle(.plain)
                    .accessibilityLabel("\(parole). Touchez pour lire le résumé.")
            }
        }
    }
}

struct OpsisMiniCover: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "OpsisMiniCover", provider: FournisseurCarte()) { VueCarte(e: $0) }
            .configurationDisplayName("Mini-cover")
            .description("La couverture du jour. Touchez-la pour la retourner et lire le résumé.")
            .supportedFamilies([.systemLarge])
            .contentMarginsDisabled()
    }
}

@main
struct OpsisWidgets: WidgetBundle {
    var body: some Widget {
        OpsisMiniCover()
        OpsisWidget()
    }
}
