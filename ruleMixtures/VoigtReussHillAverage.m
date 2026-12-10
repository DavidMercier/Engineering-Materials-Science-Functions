%% Copyright 2014 MERCIER David
function voigtReussHillAverage = VoigtReussHillAverage(property, volumeFraction, varargin)
%% Function giving the Voigt-Reuss-Hill's average

% author: david9684@gmail.com

if nargin < 1
    property = [10 20 30]; % in the unit of the property
end

if nargin < 2
    l_p = length(property);
    r = rand(1, l_p);
    volumeFraction = r / sum(r); % fraction in [0, 1]
end

property = property(:).';
volumeFraction = volumeFraction(:).';

if ~isnumeric(property) || ~isvector(property) || isempty(property) || any(~isfinite(property))
    error('VoigtReussHillAverage:InvalidProperty', 'property must be a non-empty finite numeric vector.');
end
if any(property <= 0)
    error('VoigtReussHillAverage:NonPositiveProperty', 'property entries must be > 0 for Reuss averaging.');
end
if ~isnumeric(volumeFraction) || ~isvector(volumeFraction) || any(~isfinite(volumeFraction))
    error('VoigtReussHillAverage:InvalidVolumeFraction', 'volumeFraction must be a finite numeric vector.');
end
if numel(property) ~= numel(volumeFraction)
    error('VoigtReussHillAverage:SizeMismatch', 'property and volumeFraction must have the same number of elements.');
end
if any(volumeFraction < 0)
    error('VoigtReussHillAverage:NegativeVolumeFraction', 'volumeFraction entries must be >= 0.');
end
if abs(sum(volumeFraction) - 1) > 1e-10
    error('VoigtReussHillAverage:VolumeFractionSum', 'volumeFraction must sum to 1.');
end

voigtAverage = sum(volumeFraction .* property);
reussAverage = (sum(volumeFraction ./ property))^(-1);

voigtReussHillAverage = (voigtAverage+reussAverage)/2;

end