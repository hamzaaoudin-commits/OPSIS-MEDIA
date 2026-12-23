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
            h[id] = Histoire(id: id, titre: t, minutes: m, empreinte: e)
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

    static func image(_ h: Histoire) async -> UIImage? {
        let nom = "\(h.id)-\(h.empreinte).jpg"
        let f = dossier.appendingPathComponent(nom)
        if let d = try? Data(contentsOf: f), let i = UIImage(data: d) { return i }
        guard let d = await telecharger(nom), let i = UIImage(data: d) else { return nil }
        try? d.write(to: f, options: .atomic)
        return i
    }

    /// ne garde que les couvertures utiles
    static func menage(_ noms: Set<String>) {
        let tous = (try? FileManager.default.contentsOfDirectory(atPath: dossier.path)) ?? []
        for n in tous where n.hasSuffix(".jpg") && !noms.contains(n) {
            try? FileManager.default.removeItem(at: dossier.appendingPathComponent(n))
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
    func placeholder(in context: Context) -> Entree {
        Entree(date: Date(), histoire: Magasin.local()?.histoire(le: Date()), image: nil)
    }

    func getSnapshot(in context: Context, completion: @escaping (Entree) -> Void) {
        Task {
            let c = await Magasin.calendrier()
            let h = c?.histoire(le: Date())
            var i: UIImage?
            if let h = h { i = await Magasin.image(h) }
            completion(Entree(date: Date(), histoire: h, image: i))
        }
    }

    /// aujourd'hui, demain et après-demain sont préparés d'avance : le changement se fait à minuit, même sans réseau
    func getTimeline(in context: Context, completion: @escaping (Timeline<Entree>) -> Void) {
        Task {
            let c = await Magasin.calendrier()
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
                    i = await Magasin.image(h)
                    noms.insert("\(h.id)-\(h.empreinte).jpg")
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
    private var parole: String { "Histoire du jour : \(e.histoire?.titre ?? "OPSIS")\(e.histoire.map { ", \($0.minutes) minutes" } ?? "")" }

    var body: some View {
        contenu
            .widgetURL(URL(string: e.histoire.map { "opsis://histoire/\($0.id)" } ?? "opsis://jour"))
            .accessibilityElement(children: .ignore)
            .accessibilityLabel(parole)
    }

    @ViewBuilder private var contenu: some View {
        switch famille {
        case .accessoryRectangular: verrou.fondOpsis(Color.clear)
        case .systemMedium: moyen.fondOpsis(encre)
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

    private var moyen: some View {
        GeometryReader { g in
            HStack(spacing: 0) {
                Couverture(image: e.image).frame(width: g.size.height * 0.74)
                VStack(alignment: .leading, spacing: 5) {
                    Text("HISTOIRE DU JOUR").font(texte(10)).kerning(0.6).foregroundColor(rouge).lineLimit(1)
                    Text(nom).font(titre(27)).foregroundColor(os).lineLimit(4).minimumScaleFactor(0.65)
                    Spacer(minLength: 0)
                    HStack {
                        Text(duree).foregroundColor(os.opacity(0.65))
                        Spacer()
                        Text("OPSIS").kerning(1.6).foregroundColor(os.opacity(0.65))
                    }
                    .font(texte(11))
                }
                .padding(.horizontal, 15).padding(.vertical, 15)
            }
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
    @ViewBuilder func fondOpsis(_ c: Color) -> some View {
        if #available(iOS 17.0, *) {
            containerBackground(c, for: .widget)
        } else {
            background(c)
        }
    }
}

@main
struct OpsisWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "OpsisHistoireDuJour", provider: Fournisseur()) { VueWidget(e: $0) }
            .configurationDisplayName("Histoire du jour")
            .description("L'histoire vraie du jour. Touchez pour la lire.")
            .supportedFamilies([.systemSmall, .systemMedium, .systemLarge, .accessoryRectangular])
            .contentMarginsDisabled()
    }
}
