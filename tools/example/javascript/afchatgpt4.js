/*!
 * Select2 4.0.10 | https://github.com/select2/select2/blob/master/LICENSE.md
 */

!(function () {
    if (jQuery && jQuery.fn && jQuery.fn.select2 && jQuery.fn.select2.amd) {
      var e = jQuery.fn.select2.amd;
    }
    e.define("select2/i18n/af", [], function () {
      return {
        errorLoading: function () {
          return "Die resultate kon nie gelaai word nie.";
        },
        inputTooLong: function (e) {
          var n = e.input.length - e.maximum;
          var r = "Verwyders asseblief " + n + " character";
          if (n != 1) {
            r += "s";
          }
          return r;
        },
        inputTooShort: function (e) {
          return (
            "Voer asseblief " +
            (e.minimum - e.input.length) +
            " of meer karakters"
          );
        },
        loadingMore: function () {
          return "Meer resultate word gelaai…";
        },
        maximumSelected: function (e) {
          var n = "Kies asseblief net " + e.maximum + " item";
          if (e.maximum != 1) {
            n += "s";
          }
          return n;
        },
        noResults: function () {
          return "Geen resultate gevind";
        },
        searching: function () {
          return "Besig…";
        },
        removeAllItems: function () {
          return "Verwyder alle items";
        },
      };
    });
    e.define;
    e.require;
  })();
  