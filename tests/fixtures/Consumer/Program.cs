using AtomUI;
using AtomUI.DesignLanguages.AntDesign;
using AtomUI.Desktop.Controls;
using AtomUI.Desktop.Controls.Themes.AntDesign;
using AtomUI.Localization;
using Avalonia;
using Avalonia.Headless;
using Avalonia.Media;

namespace AtomUI.LanguagePacks.Consumer;

public static class Program
{
    private static int _checks;
    private static readonly List<string> Failures = [];

    public static int Main()
    {
        AppBuilder.Configure<ConsumerApplication>()
                  .UseHeadless(new AvaloniaHeadlessPlatformOptions())
                  .UseAtomUI(builder =>
                  {
                      builder.UseLanguages(LanguageTags.EnUS, [LanguageTags.EnUS, .. Expectations.Languages]);
                      builder.UseDesktopControls();
#if CONSUMER_FULL
                      builder.UseDesktopDataGrid();
                      builder.UseDesktopColorPicker();
                      builder.UseAntDesign(language => language.AddDesktopControls()
                                                               .AddDesktopDataGrid()
                                                               .AddDesktopColorPicker());
#else
                      builder.UseAntDesign(language => language.AddDesktopControls());
#endif
                  })
                  .SetupWithoutStarting();

        var application = Application.Current ?? throw new InvalidOperationException("Application was not initialized.");
        var localizer = application.GetLocalizer() ?? throw new InvalidOperationException("No localizer.");
        var manager = application.GetLanguageManager() ?? throw new InvalidOperationException("No language manager.");
        var flow = application.GetFlowDirectionSettings();

        Expectations.CheckSource(localizer, Expect);
        foreach (var language in Expectations.Languages)
        {
            manager.ChangeLanguage(language);
            Expect(language, "Language", manager.Current.CurrentLanguage.ToString(), language.ToString());
            var rtl = Expectations.RightToLeft.Contains(language.ToString());
            Expect(language, "TextDirection", manager.Current.TextDirection.ToString(),
                (rtl ? LanguageTextDirection.RightToLeft : LanguageTextDirection.LeftToRight).ToString());
            Expect(language, "FlowDirection", flow.EffectiveDirection.ToString(),
                (rtl ? FlowDirection.RightToLeft : FlowDirection.LeftToRight).ToString());
            Expectations.Check(language, localizer, Expect);
        }
        manager.ChangeLanguage(LanguageTags.EnUS);
        Expectations.CheckSource(localizer, Expect);

        foreach (var failure in Failures)
        {
            Console.Error.WriteLine(failure);
        }
        Console.WriteLine($"{_checks} checks, {Failures.Count} failures, {Expectations.Languages.Length} languages.");
        return Failures.Count == 0 ? 0 : 1;
    }

    private static void Expect(LanguageTag language, string key, string actual, string expected)
    {
        _checks++;
        if (!string.Equals(actual, expected, StringComparison.Ordinal))
        {
            Failures.Add($"{language} {key}: expected \"{expected}\", got \"{actual}\"");
        }
    }
}

public partial class ConsumerApplication : Application;
